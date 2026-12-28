# Nmap

**Purpose:** port and service enumeration.

```bash
nmap -sCV -oA scan $TARGET
nmap -p- --min-rate 5000 $TARGET
sudo nmap -sU --top-ports 50 $TARGET
```

**Common errors:** host looks down, add `-Pn`.
