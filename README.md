# NEXUS AD MANAGER — Enterprise Active Directory & Centralized Network Management System

A full-stack Systems and Network Administration (SNA) semester project built for **Windows 10 Pro**, integrating a **React + TypeScript + Tailwind CSS** enterprise console, a **Python FastAPI + SQLite + ldap3** backend, a **Samba Active Directory Domain Controller** on an **Ubuntu VMware VM**, and a **Cisco Packet Tracer** segmented enterprise VLAN simulation.

---

## Architecture Overview

1. **Windows 10 Pro Host (Primary Application & Development)**
   - **Frontend (`frontend/`)**: React 18, TypeScript, Vite, Tailwind CSS, Lucide Icons, Recharts, React Router, TanStack Table.
   - **Backend (`backend/`)**: Python 3.12, FastAPI, SQLAlchemy, SQLite (`backend/data/nexus_ad.db`), `ldap3`, PyJWT, Cryptography (Fernet).
2. **Ubuntu VM in VMware Workstation (Samba AD DC)**
   - Provides real Active Directory Services, LDAP/LDAPS (`389`/`636`), Kerberos, internal AD DNS, Organizational Units, Domain Users, Security Groups, Domain Computers, and GPO containers (`corp.example.test` / `dc1.corp.example.test`).
   - See [Samba AD DC Setup Guide](docs/SAMBA_AD_DC_SETUP.md) and [`scripts/inspect-ubuntu-ad.sh`](scripts/inspect-ubuntu-ad.sh).
3. **Cisco Packet Tracer Lab (Isolated Network Simulation)**
   - Router-on-a-Stick (`HQ-Core-R1`), Layer 2 Switch (`HQ-Access-SW1`), `Server-PT` (DHCP, DNS, HTTP, FTP, Syslog), and three departmental VLANs (VLAN 10 IT, VLAN 20 HR, VLAN 30 Finance) with Extended ACL segmentation.
   - See [Cisco Packet Tracer Lab Guide](docs/CISCO_PACKET_TRACER_LAB.md), [`cisco/router-r1.ios`](cisco/router-r1.ios), and [`cisco/switch-sw1.ios`](cisco/switch-sw1.ios).

---

## Implemented Modules

- **First-Time Administrator Setup & Secure Login**: Zero hardcoded credentials; PBKDF2-HMAC-SHA256 password hashing; revocable SQLite-backed JWT sessions with expiry countdown.
- **Main Dashboard**: Live AD statistics (or explicit unavailability warning without fabricated numbers in Live mode), department headcount bar chart, account status donut chart, directory health, recent users, and audit feed.
- **User Management**: TanStack Table, search & department/status filters, create user (with real Samba AD `unicodePwd` provisioning), edit attributes, enable/disable, unlock, password reset, and user profile slide-over.
- **Departments & OUs**: Manage IT, HR, Finance, Management, and custom departments mapped to AD Organizational Units and VLAN subnets.
- **Groups & Permissions**: Create Security/Distribution groups, inspect members, add/remove users.
- **Domain Computers**: Inventory workstations/servers, pre-stage computer accounts, enable/disable, and move between OUs.
- **Password & Account Controls**: Read/update Samba AD domain password & lockout policies (`minPwdLength`, `maxPwdAge`, `lockoutThreshold`, `lockoutDuration`) and remediate locked/disabled accounts.
- **Group Policies**: Inspect live AD GPOs (`CN=Policies,CN=System`) and enterprise security baseline controls.
- **Cisco Network Lab**: Interactive SVG topology, VLAN & IP addressing tables, copyable IOS configs, ACL matrix, Server-PT setup, and interactive verification checklist.
- **Activity Logs**: Full SQLite audit log with filtering and CSV export.
- **System Settings**: Configurable Samba AD DC IP/host, LDAPS/StartTLS, Live vs Offline Sandbox mode toggle, live RootDSE connection test, and console admin password management.

---

## Quick Start (Windows 10 Pro)

### 1. Backend Setup

```powershell
cd "c:\Users\Admin\Desktop\SNA Project\backend"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 2. Frontend Setup

In a second PowerShell window:

```powershell
cd "c:\Users\Admin\Desktop\SNA Project\frontend"
npm install
npm run dev
```

Or launch both together via PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File "c:\Users\Admin\Desktop\SNA Project\scripts\start-dev.ps1"
```

Open `http://localhost:5173` in your browser. On first launch, complete the **First-Time Administrator Setup** screen to create your root administrator account.

---

## Running Automated Verification

### Backend Tests (`pytest`)

```powershell
cd "c:\Users\Admin\Desktop\SNA Project"
.\backend\.venv\Scripts\python.exe -m pytest backend\tests\test_api.py -v
```

### Frontend TypeScript & Production Build

```powershell
cd "c:\Users\Admin\Desktop\SNA Project\frontend"
npm run build
```
