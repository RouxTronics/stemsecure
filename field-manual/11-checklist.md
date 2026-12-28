## CPTS Exam Checklist

> Use this during the exam to track progress across hosts.

- [ ] Recon complete — all ports, all services
- [ ] Web enumeration complete — dirs, vhosts, params
- [ ] Credentials found and tested
- [ ] Foothold obtained
- [ ] Local enumeration run (linpeas/winpeas)
- [ ] Privesc vector identified
- [ ] Root/SYSTEM obtained
- [ ] Flags captured — user.txt / root.txt
- [ ] Finding documented in SysReptor
- [ ] Screenshots taken for evidence

## Environment Checklist

- [ ] VPN connected to the target range
- [ ] Obsidian engagement note created from the template
- [ ] tmux session up: recon / shell / notes / proxychains panes
- [ ] Env vars exported, `recon/exploit/loot` dirs created
- [ ] Burp running, browser proxied
- [ ] Screenshot tool ready (Flameshot)

## Enumeration Checklist

- [ ] All TCP ports scanned
- [ ] UDP top 200 scanned
- [ ] All services version-identified
- [ ] Web directories enumerated
- [ ] Vhosts/subdomains checked
- [ ] Parameters fuzzed on interesting endpoints
- [ ] Each service manually poked
- [ ] Pre-Attack Hypothesis written

## Foothold Checklist

- [ ] Hypothesis written down before touching exploits
- [ ] Exploit source reviewed before running
- [ ] Default creds tried before any brute force
- [ ] Shell obtained and immediately stabilised
- [ ] Vector documented (what, why it worked)
- [ ] user.txt / initial proof captured

## Lateral Movement Checklist

- [ ] All credential material on current host found
- [ ] NTLM hashes / plaintext creds extracted if possible
- [ ] All discovered creds tested against all reachable hosts
- [ ] New hosts added to scope and fully enumerated
- [ ] Network diagram updated
- [ ] Each lateral movement path documented in SysReptor

## PrivEsc Checklist

- [ ] linpeas/winpeas output reviewed fully
- [ ] sudo -l / whoami /priv checked
- [ ] SUID / token privileges checked
- [ ] Cron / scheduled tasks checked
- [ ] Credentials hunted
- [ ] Root/SYSTEM shell obtained
- [ ] Root flag captured — /root/root.txt or C:\Users\Administrator\Desktop\root.txt
- [ ] Vector documented in SysReptor finding
- [ ] Screenshot of root/SYSTEM shell taken

## Post-Exploitation Checklist

- [ ] Root / SYSTEM confirmed with id/whoami
- [ ] Root flag captured and screenshot taken
- [ ] /etc/shadow or SAM dumped and cracking attempted
- [ ] SSH keys of all users collected
- [ ] Windows credential manager checked
- [ ] Internal network interfaces noted
- [ ] All credential material added to loot table
- [ ] Tools removed from target
- [ ] History cleared
- [ ] Finding documented in SysReptor with evidence

## Active Directory Checklist

- [ ] BloodHound data collected and imported
- [ ] Attack path to DA identified
- [ ] Kerberoastable / ASREPRoastable accounts checked
- [ ] ACL misconfigs checked
- [ ] AD CS templates checked (`certipy find -vulnerable`)
- [ ] DA credentials obtained
- [ ] DCSync run — krbtgt hash dumped
- [ ] Domain Admin shell obtained
- [ ] All findings documented in SysReptor

## Web Attacks Checklist

- [ ] All directories and files enumerated
- [ ] All vhosts discovered
- [ ] All parameters tested for injection
- [ ] SQLi tested — manual first, SQLMap second
- [ ] IDOR tested on every ID-bearing endpoint, read and write
- [ ] SSTI tested where user input reaches a template
- [ ] XSS tested on all input fields
- [ ] File upload tested — extension and content-type bypass
- [ ] SSRF tested on URL parameters
- [ ] LFI/RFI tested on file parameters
- [ ] XXE tested on XML inputs
- [ ] Command injection tested on OS-interacting inputs


## Password Attacks Checklist

- [ ] Hash type identified correctly
- [ ] Default credentials tried first
- [ ] Targeted wordlist tried before rockyou
- [ ] Lockout policy checked before spraying
- [ ] All cracked creds tested against all services
- [ ] Findings documented in SysReptor

## Pivoting Checklist

- [ ] All interfaces on pivot host identified
- [ ] Internal network segments mapped
- [ ] Tunnel established and tested
- [ ] Internal host enumeration complete via tunnel
- [ ] Network diagram drawn in Obsidian / Excalidraw
- [ ] Each internal host approached with full recon cycle

## Report Checklist

- [ ] All findings documented in SysReptor with CVSS scores
- [ ] Every finding has evidence screenshots with captions
- [ ] Every finding has reproducible steps
- [ ] All hashes and passwords redacted in screenshots
- [ ] Attacked hosts summary table complete
- [ ] Executive summary written last
- [ ] Report rendered to PDF in SysReptor
- [ ] PDF file size under 20MB
- [ ] Report reviewed end-to-end before submission
