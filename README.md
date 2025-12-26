# Client–Server Communication System  
**Python Socket Programming Project**

---

## Overview
This project is a **client–server communication system** implemented in **Python using TCP sockets**.  
It demonstrates the fundamentals of **network programming**, **concurrent connections**, and **real-time message exchange** between multiple clients and a central server.

The system allows multiple clients to connect to a server, register with a username, and exchange messages in real time through a shared communication channel.

---

## Architecture
The project follows a classic **client–server model**:

- A **central server** listens for incoming connections
- Multiple **clients** connect to the server over TCP
- Each client communicates through a persistent socket connection
- Messages are broadcast to all connected clients except the sender

Concurrency is achieved using **multithreading**, allowing the server to handle multiple clients simultaneously.

---

## Server Description
The server:
- Listens on a configurable TCP port
- Accepts incoming client connections
- Registers each client with a username
- Handles each client in a dedicated thread
- Broadcasts received messages to all other connected clients
- Safely removes disconnected clients

The server maintains an internal mapping between sockets and usernames to correctly identify message senders.

---

## Client Description
The client:
- Connects to a specified server port
- Sends a username upon connection
- Uses a background thread to receive messages asynchronously
- Allows real-time message sending via terminal input
- Supports clean exit and connection termination

This design ensures incoming messages do not block user input.

---

## Features
- TCP-based client–server communication  
- Multi-client support  
- Multithreaded server architecture  
- Asynchronous message receiving on the client side  
- Username-based message identification  
- Real-time message broadcasting  
- Graceful handling of client disconnects  

---

## Technologies Used
- **Python**
- **socket** – Low-level network communication
- **threading** – Concurrent client handling
- **TCP/IP** – Reliable transport protocol
- **Terminal-based I/O**

---

## Educational Goals
Through this project, I gained hands-on experience with:
- Client–server networking models
- TCP socket communication
- Multithreaded application design
- Synchronization of concurrent connections
- Real-time data exchange
- Error handling in networked systems

This project strengthened my understanding of **how networked applications operate at a low level**, without relying on high-level frameworks.

---

## Limitations
- Communication is unencrypted (plain TCP)
- No authentication beyond username input
- No message persistence
- Local network usage by default

These limitations are intentional and align with the project’s educational focus.

---

## Future Improvements
Possible enhancements include:
- TLS encryption for secure communication
- Authentication and access control
- Command handling (private messages, user lists)
- Message logging
- GUI-based client
- Improved error handling and resilience

---

## Ethical Disclaimer
⚠️ **This project is intended for educational and authorized use only.**

- It must not be used to intercept or manipulate unauthorized communications  
- It must only be run in environments you own or have permission to use  

The goal of this project is to understand networking principles, not to enable misuse.

---

## Relevance
Client–server communication is a foundational concept in:
- Distributed systems
- Network security
- Real-time applications
- Messaging platforms
- Multiplayer games

Understanding socket-level communication provides valuable insight into how higher-level networked systems are built.
