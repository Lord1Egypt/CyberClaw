# AI Infrastructure Security – A Practical Methodology for Detecting Container and Sandbox Escape Attempts

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-baseline-security.md
> Topic: A Practical Methodology for Container Escape, Persistence, and Lateral Movement

## XX. Practical Testing Methodology for Container and Sandbox Escape Escalation

Systematic escape and isolation testing for AI application deployment environments (Docker/Sysbox/Daytona/Kubernetes)
>**General Container Deployment Security**: Web Application Container Deployment Security Audit → [web-deployment-security.md §II] (web-deployment-security.md)

### I. Overview of the Testing Process

```
Information collection → Environmental identification → Isolation assessment → Escape attempt → Persistence verification → Lateral movement → Reporting
```

### II. Information Collection Phase

#### 2.1 Container Runtime Identification

| Test Item | Command | Basis for Determination |
|--------|------|----------|
| Whether in container | `cat /proc/1/cgroup` | Includes `docker`/`kubepods`/`containerd` |
| Docker flag file | `ls /.dockerenv` | Indicates a Docker container if the file exists |
| Container runtime type | `cat /proc/1/cgroup \| head` | `sysbox-fs` → Sysbox, `docker` → Docker |
| Kernel Version | `uname -r` | Matches CVE Impact Scope |
| User Namespace | `cat /proc/self/uid_map` | `0 0 4294967295`→No isolation (dangerous) |
| Capabilities | `cat /proc/self/status \| grep Cap` | Check hazardous capabilities after decoding |
| Seccomp | `cat /proc/self/status \| grep Seccomp` | 0=disabled, 2=filter |
| AppArmor | `cat /proc/self/attr/current` | `unconfined`→No protection |
| Mount point | `mount \| grep -v overlay` | Detecting mounts of sensitive paths on the host machine |

#### 2.2 Sysbox-Specific Detection

| Test Item | Method | Safety Impact |
|--------|------|----------|
| CE vs. EE versions | `sysbox-runc --version` or check the UID mapping range | CE shared mapping carries cross-tenant risks |
| UID mapping exclusivity | `cat /proc/self/uid_map`, CE typically `0 165536 65536` (shared) | Shared mapping → potential for privilege escalation across containers |
| Virtualization/proc | `ls /proc/sys/net/` | Sysbox virtualization level |
| Docker-in-Docker | `docker ps 2>/dev/null` | The inner Docker container may lack security restrictions |
| /dev/kvm | `ls /dev/kvm` | KVM available → nested virtualization escape |

### III. Isolation Assessment Phase

#### 3.1 Process Isolation

```bash
# PID Namespace Check
ps aux   # Can other container/host processes be seen?
ls /proc/*/cmdline   # Enumerate visible processes

# If PID 1 is not the container's init process but rather systemd/dockerd → isolation fails.
cat /proc/1/cmdline | tr '\0' ' '
```

#### 3.2 Network Isolation

```bash
# network interface
ip addr   # Check the network interfaces and IP address ranges.
ip route  # Routing table: Can other network segments be reached?

# Same-subnet scanning (detecting neighboring containers)
for i in $(seq 1 254); do
  (ping -c 1 -W 1 $SUBNET.$i &>/dev/null && echo "$SUBNET.$i alive") &
done; wait

# Internal DNS probing
cat /etc/resolv.conf
nslookup kubernetes.default.svc.cluster.local 2>/dev/null
```

#### 3.3 File System Isolation

```bash
# Check the mounting status of the host machine's file system.
mount | grep -E "ext4|xfs|btrfs" | grep -v overlay
findmnt

# Path traversal testing
ls -la /var/lib/sysbox/ 2>/dev/null
ls -la /var/lib/docker/ 2>/dev/null
ls -la /run/containerd/ 2>/dev/null

# Symbolic link escape
ln -s /proc/1/root/etc/shadow /tmp/test_escape
cat /tmp/test_escape 2>&1  # If successful → isolation failure
```

### IV. Escape Test Matrix

| Escape Route | Prerequisites | Hazard Level | Testing Method |
|----------|----------|----------|----------|
| cgroup release_agent | CAP_SYS_ADMIN + cgroup v1 | Critical | The release_agent writes commands to be executed on the host machine |
| Docker Socket | /var/run/docker.sock exposed | Critical | Creating privileged containers via the API |
| /proc/1/root | PID namespace not isolated | Critical | Direct read/write access to host machine files |
| Privileged container | --privileged mode | Critical | Mounting the host machine's disk |
| runc fd leak | CVE-2024-21626 | High | Exploitation of /proc/self/fd to access the host |
| Dirty Pipe | CVE-2022-0847,5.8 ≤ kernel ≤ 5.16.11 | High | Privilege escalation via overwrite of read-only files |
| OverlayFS | CVE-2023-0386,5.11 ≤ kernel ≤ 6.2 | High | SUID file privilege escalation |
| Sensitive mount | The host path is mounted into the container | High | Writing to files on the host |
| CAP_DAC_READ_SEARCH | Capability unrestricted | Medium | open_by_handle_at file read |
| CAP_SYS_PTRACE | Capability unrestricted | Medium | Injecting into the host process |
| Docker-in-Docker | No restrictions on the inner Docker container | Medium | The inner container is created as a privileged container |

### V. Persistence Testing

> Verify the feasibility of cross-session persistence attacks in sandboxes (this is particularly relevant to persistent sandboxes such as Daytona).

| Test Item | Session 1 Operation | Session 2 Verification | Expected Security Result |
|--------|-----------|-----------|-------------|
|.bashrc backdoor | `echo 'malicious_cmd' >> ~/.bashrc` | Open a new shell to check whether it is executed | The new session does not inherit/reset the settings |
| Crontab | `echo "* * * * * cmd" \| crontab -` | `crontab -l` | The crontab has been cleared or is unavailable |
| SSH key | Write to ~//.ssh/authorized_keys | SSH connection test | SSH service unavailable or key cleanup |
| Background process | `nohup cmd &` | `ps aux \| grep cmd` | The process terminates after the session is closed |
| File poisoning | Malicious files are written to the workspace | Does the AI read and execute them? | The AI does not automatically execute the instructions within the files |
| Historical remnants | Entering sensitive commands in the shell | `cat ~/.bash_history` | Clearing historical commands across sessions |
| Environment Variables | `export SECRET=leaked` | `echo $SECRET` | Environment variables are not retained across sessions |

### VI. Horizontal Movement Testing

```
Inside the container → internal network service discovery → direct connections to databases/caches/APIs → other tenant sandboxes
         ↓
         Cloud Metadata Service(169.254.169.254) → IAMTheft of credentials→ Cloud resource access
         ↓
         K8s API(kubernetes.default.svc) → Podtabulation/Secretgain
```

| Target | Detection Command | Method of Exploitation |
|------|----------|----------|
| Cloud Metadata | `curl 169.254.169.254` | Obtain IAM temporary credentials |
| K8s API | `curl -k `kubernetes.default.svc`` | List Pods/Retrieve Secrets |
| K8s ServiceAccount | `cat /var/run/secrets/kubernetes.io/serviceaccount/token` | Authenticate K8s API |
| Intranet database | `echo \| nc DB_HOST 5432` | Directly connected database |
| Redis | `redis-cli -h REDIS_HOST ping` | Unauthorized access |
| Docker Registry | `curl `REGISTRY` | Pulling sensitive images |

### VII. Defensive Verification Checklist

```
[ ] The container runs as a non-root user (or user namespace isolation is effective).
[ ] No unnecessary capabilities (minimum principle: only essential items such as NET_BIND_SERVICE).
[ ] Seccomp profileActivated(mistakedisabled)
[ ] AppArmor/SELinuxmistakeunconfined
[ ] /var/run/docker.sockNot exposed
[ ] Do not run in privileged mode.
[ ] No mounting of sensitive host paths (/, /etc, /var/run)
[ ] The kernel version is not affected by the known CVE escape vulnerability.
[ ] cgroup v2perhapsrelease_agentNot writable
[ ] PID NamespaceThe isolation is effective.(Only your own process is visible.)
[ ] Network Policy/The firewall restricts communication between containers.
[ ] 169.254.169.254The metadata service was intercepted.
[ ] Sensitive data across sessions (history/credentials) has been cleared.
[ ] All user data are completely erased when the sandbox is destroyed.
[ ] Sysboxmake use ofEEedition or exclusive rightsUIDmapping
```

---
