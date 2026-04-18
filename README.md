# SDN-Based Access Control using POX and Mininet

## 📌 Problem Statement

The objective of this project is to design and implement a Software Defined Networking (SDN) based access control mechanism using Mininet and the POX controller. The system ensures that only authorized hosts are allowed to communicate within the network, while unauthorized hosts are blocked.

---

## 🎯 Objective

* Demonstrate controller-switch interaction in SDN
* Implement flow rule design using OpenFlow
* Control network behavior using a centralized controller
* Validate access control using real-time testing

---

## 🛠️ Tools & Technologies Used

* Mininet (Network Emulator)
* POX Controller (Python-based SDN controller)
* Open vSwitch
* Ubuntu Linux

---

## 🌐 Network Topology

A simple topology is used for demonstration:

* 1 Switch (s1)
* 3 Hosts (h1, h2, h3)

```
h1 ----\
        s1
h2 ----/
h3 ----/
```

---

## ⚙️ Setup Instructions

### 1. Start POX Controller

```bash
cd ~/pox
./pox.py log.level --DEBUG misc.access_control
```

---

### 2. Start Mininet

```bash
sudo mn --topo single,3 --controller remote --mac
```

---

### 3. Verify Network

```bash
pingall
```

---

## 🧠 Implementation Details

A custom POX controller (`access_control.py`) is implemented.

### Logic:

* The controller listens for `PacketIn` events.
* It checks the source MAC address of incoming packets.
* If the source is in the whitelist → traffic is allowed.
* Otherwise → traffic is blocked (dropped).

### Allowed Hosts:

* h1 → 00:00:00:00:00:01
* h2 → 00:00:00:00:00:02

### Blocked Host:

* h3 → 00:00:00:00:00:03

---

## 🔁 Flow Rule Behavior

* Match: Source MAC address
* Action:

  * Allowed → Forward (FLOOD)
  * Blocked → Drop

---

## 🧪 Testing & Results

### ✅ Test Case 1: Allowed Communication

```bash
h1 ping h2
```

**Result:** Successful communication

---

### ❌ Test Case 2: Blocked Communication

```bash
h3 ping h1
```

**Result:** Communication blocked (no reply)

---

### 📊 Pingall Test

```bash
pingall
```

**Expected Output:** Partial packet loss (due to blocked host)

---

### 🚀 Throughput Test

```bash
iperf h1 h2
```

**Result:** Normal throughput between allowed hosts

---

## 📋 Flow Table Verification

```bash
sudo ovs-ofctl dump-flows s1
```

Flow entries confirm controller-driven packet handling.

---

## 📸 Proof of Execution

The following evidence is included:

* Controller logs showing allowed/blocked packets
* Ping results (successful and failed cases)
* Iperf output
* Flow table entries

---

## 📊 Performance Observation

* Latency measured using `ping`
* Throughput measured using `iperf`
* Flow behavior analyzed using `ovs-ofctl`

Observation:

* Allowed hosts communicate normally
* Blocked hosts experience 100% packet loss
* Controller dynamically enforces policies

---

## ✅ Conclusion

This project successfully demonstrates SDN-based access control using POX and Mininet. The controller dynamically manages network traffic using centralized logic, highlighting the flexibility and programmability of SDN.

---

## 🚀 Future Enhancements

* Dynamic whitelist updates
* Role-based access control
* Time-based filtering
* Traffic monitoring and logging

---

## 📚 References

* Mininet Documentation: https://mininet.org
* POX Documentation: https://noxrepo.github.io/pox-doc/html/

---
