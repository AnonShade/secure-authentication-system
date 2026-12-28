# Secure Authentication System

A Python-based client-server authentication system developed using a security-driven development approach. The project focuses on implementing authentication functionality while analyzing potential security weaknesses, strengthening the implementation, and validating security controls through practical testing.

## 1. Project Overview

The Secure Authentication System is a client-server application that provides user registration and login functionality over a TLS-secured TCP connection.

The project goes beyond basic authentication implementation by incorporating security analysis and hardening throughout the development process.

Each component was developed, analyzed for potential weaknesses, improved where necessary, and tested to validate its behavior.

## 2. Development Methodology

The project follows an iterative security-focused development lifecycle:

**Build → Analyze → Harden → Validate**

- **Build:** Implement application components and functionality.
- **Analyze:** Examine the implementation and identify potential security weaknesses.
- **Harden:** Improve the design and implementation to address identified weaknesses.
- **Validate:** Test the resulting behavior and evaluate the effectiveness of implemented controls.

This approach was applied throughout development rather than treating security testing as a separate final phase.

## 3. System Architecture

The application uses a client-server architecture over TCP with TLS protection.

```text
              Client
        (client_login.py)
                 |
                 |
            TLS / TCP
                 |
                 v
              Server
        (server_login.py)
                 |
          +------+------+
          |             |
          v             v
      database.py   network_receive.py
          |
          v
   password_manager.py
          |
          v
      SQLite Database
```

### Project Structure

| File | Description |
|---|---|
| `client_login.py` | Provides the terminal-based interface, sends authentication requests, and processes server responses. |
| `server_login.py` | Handles client connections, TLS communication, request validation, authentication workflows, rate limiting, and logging. |
| `database.py` | Manages user registration, authentication, account lockout, and SQLite database operations. |
| `password_manager.py` | Implements password hashing, salt generation, and password verification. |
| `network_receive.py` | Handles TCP message framing, buffering, and incomplete or oversized messages. |
| `tests/` | Contains individual test scripts covering application functionality and security-related behavior. |
| `.gitignore` | Excludes local databases, private keys, logs, and generated Python files from version control. |

## 4. Security Features & Implementation

### 4.1 Password Security

- PBKDF2-HMAC-SHA256 password hashing.
- 600,000 hashing iterations.
- Unique 16-byte cryptographically random salt for each password.
- Constant-time hash comparison using `hmac.compare_digest()`.
- Dummy password verification for nonexistent usernames to help reduce timing differences during authentication.

### 4.2 Authentication Security

- Account lockout after three consecutive failed login attempts.
- 60-second account lockout duration.
- Failed-attempt tracking.
- Automatic reset of failed-attempt counters after successful authentication.
- Generic authentication failure responses to reduce username enumeration.

### 4.3 SQL Injection Mitigation

- Parameterized SQL queries.
- Separation of user input from SQL statements.
- Database constraints, including unique usernames and required fields.

### 4.4 Secure Network Communication

- TLS-secured client-server communication.
- Server certificate verification on the client.
- TCP communication with newline-delimited message framing.
- Buffering to handle fragmented TCP messages.
- Maximum message size enforcement of 4096 bytes.
- Detection of incomplete and oversized messages.

### 4.5 Input Validation

- Username validation using length restrictions and regular expressions.
- Password validation with defined length restrictions.
- Validation of supported request actions.
- JSON structure validation.
- Handling of malformed JSON and invalid UTF-8 input.
- Handling of empty and unexpected messages.

### 4.6 Rate Limiting

- Maximum of three login requests per IP address within a rolling 60-second window.
- Thread-safe access to shared rate-limiting data using `threading.Lock`.
- Separate account-level lockout mechanism implemented in the database layer.

### 4.7 Concurrency & Database Management

- Thread-based client connection handling.
- SQLite transaction management.
- Use of `BEGIN IMMEDIATE` to coordinate authentication-related database updates.
- Thread synchronization for shared rate-limiting data.

### 4.8 Logging & Error Handling

- Authentication event logging.
- Failed login and account lockout warnings.
- Rotating log files using Python's `RotatingFileHandler`.
- Maximum log file size of 1 MB.
- Three backup log files.
- Handling of TLS, socket, JSON, and message-processing errors.

## 5. Security Analysis & Hardening

Security analysis was integrated into the development process.

Potential weaknesses were examined as individual components were implemented, with improvements applied to the relevant code and design.

The work covered areas including:

- Password storage and verification.
- Authentication failure handling.
- Username enumeration considerations.
- SQL query handling.
- Network communication and message processing.
- Input validation.
- Concurrent authentication requests.
- Rate limiting and account lockout behavior.

The objective was not simply to identify weaknesses, but to understand their causes and apply appropriate improvements.

## 6. Testing & Validation

The project includes individual Python test scripts used to evaluate functionality and security-related behavior.

Testing areas include:

- User registration and authentication.
- Correct and incorrect password verification.
- Duplicate username handling.
- Password hashing and verification.
- Account lockout behavior.
- Rate limiting.
- SQL injection handling.
- Username enumeration considerations.
- TLS communication.
- TCP message framing and validation.
- Concurrent authentication requests.
- Invalid and unexpected input handling.

Tests are implemented as individual Python scripts and can be executed separately.

Example:

```powershell
py -m tests.test_password
```

Some network and integration tests require the server to be running.

## 7. Technologies

- **Language:** Python 3
- **Database:** SQLite
- **Networking:** TCP Socket Programming
- **Transport Security:** TLS / SSL
- **Cryptography:** PBKDF2-HMAC-SHA256, HMAC, and Python's `secrets` module
- **Testing:** Individual Python test scripts
- **Logging:** Python Logging Module

The implementation uses Python's standard library and does not currently require third-party packages.

## 8. Setup & Usage

### Prerequisites

- Python 3.
- Project source files.
- A matching TLS certificate and private key.

The client uses `server.crt` to verify the server certificate. The server requires the corresponding private key, `server.key`.

**Important:** Keep `server.key` private and do not upload it to the repository.

### Start the Server

From the project root directory:

```powershell
py server_login.py
```

### Start the Client

Open a separate terminal in the project root directory:

```powershell
py client_login.py
```

The server must be running before starting the client.

The application currently listens on `127.0.0.1` using port `5000`, so the provided configuration is intended for local execution.

### Run an Individual Test

From the project root:

```powershell
py -m tests.testdatabase
```

Replace `testdatabase` with the name of another test module when needed.

## 9. Current Limitations

The current implementation is designed as a local development and security-learning project.

Known limitations include:

- The server listens only on the loopback interface (`127.0.0.1`).
- Rate-limiting data is stored in memory and resets when the server restarts.
- Client connections use individual threads without an explicit application-level thread limit.
- Rate limiting is currently applied to login requests, not registration requests.
- The client interface is terminal-based.

These limitations provide opportunities for further development and improvement.

## 10. Future Improvements

Potential future enhancements include:

- More comprehensive automated testing.
- Improved connection and resource management.
- Persistent rate-limiting mechanisms.
- Expanded authentication security controls.
- Enhanced client-side interaction.
- Additional security validation and testing.

---

**Project Focus:** Secure Application Development | Authentication Security | Network Security | Security Analysis & Hardening