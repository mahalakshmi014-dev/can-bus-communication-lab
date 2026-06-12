# CAN Bus Communication Lab

## Project Overview
A Python-based simulation of a Controller Area Network (CAN bus) demonstrating multi-node communication, message arbitration, and real-time data exchange between Engine ECU, Temperature Sensor, and Dashboard nodes.

## What is CAN Bus?
CAN (Controller Area Network) is a robust serial communication protocol widely used in automotive and industrial systems for real-time communication between microcontrollers (ECUs) without a host computer.

## Simulation Architecture
- **Engine ECU (ID: 0x100):** Sends RPM data every 1 second
- **Temperature Sensor (ID: 0x200):** Sends coolant temperature every 1.5 seconds
- **Dashboard:** Listens to the virtual CAN bus and displays received RPM and temperature values

## CAN Frame Structure
| Field | Description |
|-------|-------------|
| Arbitration ID | Identifies the message/sender (priority) |
| Data Length Code (DLC) | Number of data bytes (0-8) |
| Data | Actual payload (up to 8 bytes) |

## Key Concepts Demonstrated
- Message arbitration using unique IDs (lower ID = higher priority)
- Multi-node communication over a shared bus
- Real-time data broadcasting and reception
- Virtual CAN bus simulation using python-can library

## Technologies Used
- Python 3
- python-can library (Virtual Bus interface)
- Multithreading for concurrent node simulation

## How to Run
pip install python-can
python can_simulation.py

## Output
See uploaded screenshot for simulation output showing sent and received CAN messages with IDs, RPM, and temperature values.

## Real-World Application
This simulates the kind of CAN communication used in autonomous vehicle systems (e.g., ESP32-based Drive-By-Wire systems) where multiple ECUs exchange sensor and control data over a shared bus.
