# Project: Web Security Fundamentals

## 1. Objective
To understand how web applications work and how to identify basic configuration weaknesses.

## 2. Tools Used
- Burp Suite (Community Edition)
- Browser Developer Tools (Inspect Element)

## 3. Execution
- Analyzed HTTP request/response headers.
- Used browser Developer Tools to inspect page source code for hidden comments.
- Explored robots.txt to find non-public directories.

## 4. Findings
- Discovered hidden directory information in the source code.
- Successfully intercepted a basic GET request using proxy tools.

## 5. Lessons Learned
- Learned that "client-side" code is visible to everyone.
- Understand the importance of securing sensitive paths like `/admin` or `/config`.
