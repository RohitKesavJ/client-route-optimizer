# Ashok Leyland Client Route Optimizer

**Ashok Leyland Client Route Optimizer** is a Python-based project developed during my internship at **Ashok Leyland**.  
The objective of this tool is to help managers determine the most efficient route to visit multiple clients in a single trip, minimizing travel distance and time while improving operational efficiency.

---

## Overview

The project uses route optimization algorithms powered by the **Open Source Routing Machine (OSRM) API** and visualizes the optimized path using **Folium**.  
By entering client locations, managers can generate an optimized travel route displayed on an interactive map.

This solution was designed to support field managers in making data-driven travel decisions and streamline their daily planning process.

---

## Key Features

- Calculates the shortest and most efficient route between multiple client locations  
- Displays results on an interactive map using Folium  
- Supports latitude-longitude coordinate inputs  
- Utilizes OSRM for high-performance routing and distance computation  
- Designed for practical use in a real-world business environment  

---

## Technology Stack

| Component | Description |
|------------|-------------|
| **Programming Language** | Python 3.12+ |
| **Libraries Used** | Folium, Requests, NumPy, Itertools |
| **API** | OSRM (Open Source Routing Machine) |
| **Output Format** | Interactive HTML Map |

---

## Installation and Usage

1. **Clone the Repository**
   ```cmd
   git clone https://github.com/your-username/ashok-leyland-client-route-optimizer.git
   cd ashok-leyland-client-route-optimizer
