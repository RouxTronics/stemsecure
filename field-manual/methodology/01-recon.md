# 01 · Recon & Enumeration

> Phase goal: Map every open port, identify every service and version, find every web entry point.
> Do NOT move to foothold until enumeration is exhausted.

---

## Methodology

```
1. Fast port sweep → extract open ports
2. Deep service scan on open ports only
3. UDP scan (top ports)
4. Per-service manual enumeration
5. Web enumeration (if HTTP/HTTPS present)
6. Virtual host / subdomain discovery
7. Write Pre-Attack Hypothesis before touching exploits
```

---

## Port Scanning

### Fast sweep — rustscan

```bash
rustscan -a $TARGET -r 1-65535 -t 10000 --ulimit 6500 -- -Pn \
  -oN recon/rustscan.txt -oX recon/rustscan.xml

# Extract ports
grep "^[0-9]" recon/rustscan.txt | cut -d'/' -f1 | \
  tr '\n' ',' | sed 's/,$//' > recon/open_ports.txt
PORTS=$(cat recon/open_ports.txt)
echo "Open ports: $PORTS"
```

### Deep scan — nmap

```bash
sudo nmap -sC -sV -vv -p $PORTS $TARGET -oN recon/nmap_deep

# All ports if rustscan unavailable
sudo nmap -p- --min-rate 5000 -Pn $TARGET -oN recon/nmap_all
```

**Common errors:** host looks down / 0 ports reported → add `-Pn` (skips host discovery, needed on hosts that block ping).

### UDP scan

```bash
sudo nmap -sU --top-ports 200 -Pn $TARGET -oN recon/nmap_udp
```

### NSE scripts — targeted

```bash
# SMB
nmap --script smb-enum-shares,smb-enum-users -p 445 $TARGET

# HTTP
nmap --script http-enum,http-title,http-methods -p 80,443,8080 $TARGET

# FTP
nmap --script ftp-anon,ftp-bounce -p 21 $TARGET

# SNMP
nmap --script snmp-info,snmp-brute -sU -p 161 $TARGET
```

---

## Web Enumeration

### Directory brute-force

```bash
# feroxbuster — recursive, fast
feroxbuster -u http://$DOMAIN -w /usr/share/wordlists/dirb/common.txt \
  -o recon/ferox.txt -x php,html,txt,bak --depth 3

# gobuster — clean output
gobuster dir -u http://$DOMAIN \
  -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt \
  -x php,html,txt -o recon/gobuster_dir.txt

# ffuf — flexible
ffuf -u http://$DOMAIN/FUZZ \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -o recon/ffuf_dir.json -of json -ic
```

### Virtual host discovery

```bash
# ffuf vhost
ffuf -u http://$TARGET -H "Host: FUZZ.$DOMAIN" \
  -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
  -fs <default_size> -o recon/ffuf_vhost.txt

# gobuster vhost
gobuster vhost -u http://$DOMAIN \
  -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
  --append-domain -o recon/gobuster_vhost.txt

# Add discovered vhosts to /etc/hosts
echo "$TARGET <vhost>.$DOMAIN" | sudo tee -a /etc/hosts
```

### Parameter fuzzing

```bash
# GET parameter
ffuf -u "http://$DOMAIN/page.php?FUZZ=value" \
  -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt \
  -fs <default_size>

# POST parameter
ffuf -u http://$DOMAIN/page.php -X POST \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "FUZZ=value" \
  -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt \
  -fs <default_size>
```

### Technology fingerprinting

```bash
whatweb http://$DOMAIN
curl -I http://$DOMAIN
```

---

## Service Enumeration

### FTP (21)

```bash
# Anonymous login
ftp $TARGET
# username: anonymous / password: anonymous

nmap --script ftp-anon -p 21 $TARGET

# Download all files
wget -m --no-passive ftp://anonymous:anonymous@$TARGET
```

### SSH (22)

```bash
# Check version
nc -nv $TARGET 22

# Enumerate supported auth methods
ssh -v $TARGET 2>&1 | grep "Authentications"
```

### SMB (139/445)

```bash
# Null session enumeration
smbclient -L //$TARGET -N
smbmap -H $TARGET -u '' -p ''
enum4linux-ng $TARGET

# List shares (with creds)
smbclient -L //$TARGET -U '<user>%<pass>'
smbmap -H $TARGET -u '<user>' -p '<pass>'

# Connect to share
smbclient //$TARGET/<share> -U '<user>%<pass>'
# get <file> / put <file> / ls
```

### SNMP (161 UDP)

```bash
snmpwalk -v2c -c public $TARGET
onesixtyone -c /usr/share/seclists/Discovery/SNMP/snmp.txt $TARGET
```

### MySQL (3306)

```bash
mysql -h $TARGET -u root -p
# show databases; use <db>; show tables; select * from <table>;
```

### MSSQL (1433)

```bash
impacket-mssqlclient <user>:<pass>@$TARGET -windows-auth
# SELECT name FROM sys.databases;
# EXEC xp_cmdshell 'whoami';
```

### LDAP (389/636)

```bash
ldapsearch -x -H ldap://$TARGET -b "dc=<domain>,dc=<tld>"
ldapsearch -x -H ldap://$TARGET -b "dc=<domain>,dc=<tld>" \
  -D '<user>@<domain>' -w '<pass>'
```

### RDP (3389)

```bash
nmap --script rdp-enum-encryption -p 3389 $TARGET
xfreerdp /v:$TARGET /u:<user> /p:<pass> /dynamic-resolution
```

---

## DNS Enumeration

```bash
# Zone transfer
dig axfr @$TARGET $DOMAIN

# Subdomain brute-force
gobuster dns -d $DOMAIN \
  -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt

# Reverse lookup
dig -x $TARGET @$TARGET
```

---

## Checklist — Recon Complete?

- [ ] All TCP ports scanned
- [ ] UDP top 200 scanned
- [ ] All services version-identified
- [ ] Web directories enumerated
- [ ] Vhosts/subdomains checked
- [ ] Parameters fuzzed on interesting endpoints
- [ ] Each service manually poked
- [ ] Pre-Attack Hypothesis written

---

*[← Back to Index](./README.md)*
