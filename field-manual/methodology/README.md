# Field Manual — CPTS Exam Reference

> Fast-reference during engagements. Methodology first, commands second.
> Built around the CPTS exam stages. Updated as modules are completed.

---

## Navigation

| Phase | File | Key tools |
| --- | --- | --- |
| 00 | [Pre-Engagement](00-pre-engagement.md) | tmux, env setup |
| 01 | [Recon & Enumeration](01-recon.md) | nmap, rustscan, ffuf, gobuster |
| 02 | [Foothold](02-foothold.md) | searchsploit, metasploit, curl |
| 03 | [Lateral Movement](03-lateral-movement.md) | ssh, winrm, nxc |
| 04 | [Privilege Escalation](04-privilege-escalation.md) | linpeas, winpeas, gtfobins |
| 05 | [Post-Exploitation](05-post-exploitation.md) | mimikatz, secretsdump |
| 06 | [Active Directory](06-active-directory.md) | bloodhound, impacket, rubeus, certipy |
| 07 | [Web Attacks](07-web-attacks.md) | burp, sqlmap, ffuf |
| 08 | [Password Attacks](08-password-attacks.md) | hashcat, hydra, john |
| 09 | [Pivoting & Tunneling](09-pivoting.md) | chisel, ligolo-ng, sshuttle |
| 10 | [Reporting](10-reporting.md) | SysReptor |

---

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

---

## Resources

- [HTB Machine Templates (GitHub)](https://github.com/hackthebox/public-templates/tree/master/Machine)
- [0xdf Walkthroughs](https://0xdf.gitlab.io/)
- [Ippsec Video Index](https://ippsec.rocks/#)
- [GTFOBins](https://gtfobins.github.io)
- [LOLBAS](https://lolbas-project.github.io)
- [revshells.com](https://www.revshells.com)

*[← Back to Home](../../README.md)*
