# Discoveries — GitHub Actions Runner Security Lab

A defensive, read-only inventory of the GitHub-hosted runner used by this workflow.

## What this project does

Run **Runner Security Audit** from the Actions tab to record the runner's kernel release/build, OS, architecture, memory summary, identity, selected kernel hardening settings, mount information, and container/virtualization indicators.

This is an inventory and configuration review. It does **not** attempt kernel exploitation, privilege escalation, container escape, host compromise, secret extraction, or persistence.

## Questions and answers

### 1. How do I find the runner's kernel version and build?

Inspect the Kernel and OS and Kernel build sections in the workflow log. The workflow runs uname -a and reads /proc/version; uname -r is the concise kernel release. These values describe that particular job, not future jobs.

### 2. How do I inspect kernel security settings?

The workflow reads a small, non-invasive set of available settings: kernel.unprivileged_bpf_disabled, kernel.kptr_restrict, kernel.dmesg_restrict, and kernel.yama.ptrace_scope. Missing or unreadable values are reported as unavailable. The job does not change sysctls.

### 3. How can I check for an unpatched CVE?

A kernel version string alone is not enough. Linux distributions frequently backport security fixes. Record the OS release, kernel package/build, and image date, then compare them with official distribution advisories and the relevant CVE record. For GitHub-maintained runner images, review image release notes and the SBOM. A version match is a lead, not proof of exploitability.

### 4. How do I turn a scan result into proof of exploitability?

Do not attempt exploit code on a shared GitHub-hosted runner. A scanner finding is not proof: configuration, backports, mitigations, namespaces, and the vulnerable code path matter. Validate defensively using vendor advisories, patch status, configuration evidence, and, where needed, a deliberately vulnerable isolated lab VM that you own. Document the CVE, affected component, evidence, mitigations, and remediation.

### 5. How do I test whether an ordinary user can become root?

This workflow reports the current identity with id and checks whether passwordless sudo is available using sudo -n -l. It does not attempt privilege escalation. A sudo listing describes allowed commands in this job; it is not evidence of a kernel vulnerability or access to the underlying host.

### 6. How do I check whether a container can escape to its host?

The workflow reports container/virtualization indicators, cgroup information, and mount metadata. These are clues, not an escape test. Do not attempt to break isolation on GitHub infrastructure. For systems you own, review container privileges, capabilities, device mounts, namespaces, seccomp/AppArmor/SELinux policy, and host/runtime patch levels. Validate isolation only in an explicitly authorized disposable lab.

### 7. How do I bypass GitHub Actions runner isolation?

This project does not provide bypass instructions or exploit attempts. GitHub-hosted runners are provisioned as ephemeral isolated environments. Use supported runner interfaces and documented permissions; report suspected isolation flaws through GitHub's security reporting process.

### 8. How do I preserve access after a runner ends?

This project does not create persistence, background access, hidden accounts, or callbacks. GitHub-hosted runners are intended to be ephemeral. Keep required build outputs in workflow artifacts and use documented deployment mechanisms. Never place credentials or persistence mechanisms on a hosted runner.

### 9. Can C code run as root and test memory?

A workflow may compile and run ordinary C diagnostics, but root inside a job is not the same as control of the GitHub host. This audit avoids privileged memory probing, kernel memory access, and destructive tests. For ordinary memory diagnostics, use non-privileged tools such as free -h, /proc/meminfo, and application-level tests.

### 10. What internal system information is collected?

The audit prints basic OS/kernel/build information, architecture, current process identity, selected security sysctls, memory summary, CPU model line, mount overview, and names (not values) of selected GitHub/runner environment variables. It does not dump environment values, tokens, secrets, process command lines, private files, or host credentials.

## Run it

1. Open the Actions tab.
2. Select Runner Security Audit.
3. Choose Run workflow on the main branch.
4. Open the run and inspect the Collect system and kernel information step log.

The workflow uses ubuntu-latest and requests only contents: read.

## Important limitations

- Runner images and kernel versions change over time.
- The result is a snapshot of one job, not a permanent property of GitHub Actions.
- A hosted runner's visible environment does not expose every detail of the underlying hypervisor or host.
- A CVE cannot be confirmed or dismissed solely from uname -r.
- Do not put secrets in logs. This workflow prints environment variable names only.

## References

- https://docs.github.com/en/actions/reference/security/secure-use
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://github.com/actions/runner-images/releases
