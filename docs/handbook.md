# Aetheris Orbital Logistics: Standard Operating Handbook

## Document Metadata

Document Version: 4.2.1

Effective Date: October 15, 2026

Classification: Internal Use Only – Level 2 Clearance

Author: Office of Orbital Operations & Compliance

Review Cycle: Semi-Annual

## 1. Welcome and Mission Statement

Welcome to Aetheris Orbital Logistics (AOL). As a premier provider of low-Earth orbit (LEO) cargo transport, satellite maintenance, and debris mitigation services, our mission is to make the space economy sustainable, reliable, and accessible for commercial and scientific partners worldwide.

This handbook serves as the primary operational guide for all ground crew, flight directors, mission specialists, and administrative personnel. Every employee is expected to familiarize themselves with the protocols outlined in this document to ensure mission success and personnel safety.

Our core values center on Precision, Transparency, Sustainability, and Resilience. When faced with ambiguity during an anomaly or high-stress situation, these four pillars should guide every decision you make.

## 2. Organizational Structure and Communication

### 2.1 Department Overview

Aetheris Orbital Logistics is divided into four primary operational divisions: Flight Dynamics & Navigation, Payload Integration, Ground Station Engineering, and Regulatory Compliance & Safety. Each division is led by a Vice President who reports directly to the Chief Operations Officer (COO).

The Flight Dynamics & Navigation division operates out of our primary mission control facility in Heraklion, Greece, with backup control centers located in Houston, Texas, and Perth, Australia.

### 2.2 Communication Protocols

During standard operations, all internal, non-critical communication must take place via the encrypted corporate messaging platform, AetherChat. Emails are reserved for formal documentation, vendor agreements, and cross-departmental summaries.

During active launch windows or orbital maneuvering events (defined as T-minus 4 hours to T-plus 6 hours), all mission-critical personnel must switch to the dedicated voice loops. Radio discipline is mandatory: use clear callsigns, keep transmissions brief, and always await read-back confirmation for thruster burn parameters.

In the event of a primary communications blackout lasting more than 90 seconds, the Flight Director must immediately authorize failover to the secondary Ka-band satellite relay network.

## 3. Payload Integration and Hazardous Materials

### 3.1 Cleanroom Standards

All payloads destined for our *Vanguard-class* reusable cargo shuttles must undergo final integration inside an ISO Class 7 cleanroom. Personnel entering the integration bay are required to wear full bunny suits, nitrile gloves, hairnets, and anti-static booties.

Personal electronic devices, cosmetics, paper notebooks, and food or beverages are strictly prohibited inside the cleanroom airlock. Only lint-free cleanroom paper and approved pressurized ballpoint pens may be used for manual logging.

### 3.2 Hazardous Materials Classification

Payloads containing propellant, pressurized vessels, radioactive isotopes (such as radioisotope thermoelectric generators), or lithium-ion battery banks exceeding 500 Wh must be flagged during the initial Payload Readiness Review (PRR).

Hazardous materials must be stored in Bunkers C or D at the Payload Processing Facility. The maximum allowable ambient temperature inside these bunkers is 18 degrees Celsius, with relative humidity strictly maintained between 30% and 45%.

Any spill or leak of hypergolic fuel (such as hydrazine or nitrogen tetroxide) requires an immediate evacuation of a 500-meter radius around the affected building. Only the specialized HazMat Containment Team equipped with Self-Contained Atmospheric Protective Ensembles (SCAPE) may re-enter the zone.

## 4. Orbital Mechanics and Telemetry Standards

### 4.1 Coordinate Systems and Timekeeping

To prevent catastrophic conversion errors, all internal Aetheris systems, flight logs, and telemetry streams must exclusively utilize Coordinated Universal Time (UTC) formatted in ISO 8601 (YYYY-MM-DDTHH:MM:SSZ). Local time zones are never permitted in flight software or mission timelines.

Position and velocity vectors for all orbital assets must be expressed in the Earth-Centered Inertial (ECI) frame using the J2000 epoch. Metric units (meters, kilograms, seconds, and Newtons) are mandatory across all engineering teams; imperial units are strictly banned from all schematics and calculations.

### 4.2 Collision Avoidance (COLA) Protocols

Aetheris continuously monitors conjunction data messages (CDMs) provided by our Space Situational Awareness (SSA) partners. If any tracked piece of orbital debris or foreign satellite has a predicted Probability of Collision ($P_c$) greater than $1 \times 10^{-4}$ with an Aetheris asset, a Level 1 Alert is triggered.

Upon receiving a Level 1 Alert, the Flight Dynamics Officer (FDO) has exactly 2 hours to compute a Debris Avoidance Maneuver (DAM). The burn must be designed to increase the miss distance to a minimum of 5 kilometers radially and 10 kilometers in-track.

If the $P_c$ exceeds $1 \times 10^{-3}$, the Flight Director holds unilateral authority to execute the DAM immediately without waiting for executive board approval.

## 5. IT Security and Data Governance

### 5.1 Access Control and Encryption

All telemetry data, orbital ephemeris files, and client payload schematics are classified as Level 2 or higher. Remote access to the mission control network requires a hardware-based FIDO2 security key combined with a rotating 16-character alphanumeric passphrase.

Data at rest must be encrypted using AES-256, and data in transit must utilize TLS 1.3 or higher. Storing company source code or telemetry logs on personal cloud storage services, USB flash drives, or unauthorized third-party AI tools is grounds for immediate termination.

### 5.2 Incident Response

If an employee suspects a phishing attempt, malware infection, or unauthorized physical access to a terminal, they must immediately disconnect the affected machine from the Ethernet/Wi-Fi network and call the Security Operations Center (SOC) hotline at extension 9911. Do not power off the machine, as volatile memory must be preserved for forensic analysis.

## 6. Human Resources, Benefits, and Travel

### 6.1 Working Hours and Shift Differentials

Standard administrative staff work Monday through Friday, 09:00 to 17:30 local time, with a 30-minute unpaid lunch break. Because space operations are continuous, Flight Control and Ground Station personnel operate on a rotating 24/7 schedule consisting of three 8-hour shifts: Alpha (00:00–08:00), Bravo (08:00–16:00), and Charlie (16:00–24:00).

Personnel assigned to the Alpha night shift receive a 20% shift differential added to their base hourly rate. Weekend shifts (Saturday and Sunday) carry an additional 15% premium.

### 6.2 Leave Policies and Mission Blackouts

Full-time employees accrue 25 days of paid time off (PTO) per calendar year, accrued monthly. Unused PTO may be carried over into the next fiscal year up to a maximum cap of 10 days.

Mission-critical personnel should note that Annual Mission Blackout Windows occur during major launch campaigns (typically the second week of April and the third week of October). PTO requests during blackout windows require written approval from both the direct supervisor and the Division Vice President at least 60 days in advance.

### 6.3 Expense Reimbursement

Business travel must be booked through the corporate portal at least 14 days prior to departure. The daily per diem for meals and incidental expenses is set at 85 EUR for European Union destinations and 95 USD for international destinations outside the EU.

Alcoholic beverages, first-class airfare upgrades, and personal entertainment expenses are strictly non-reimbursable. All itemized receipts must be submitted via the expense portal within 15 business days of returning from travel.

## 7. Emergency Procedures and Facility Safety

### 7.1 Fire and Evacuation

In the event of a fire alarm at the Heraklion Mission Control Center, all non-essential personnel must immediately evacuate via the nearest illuminated stairwell—never use elevators—and proceed to Assembly Point Beta located in the north parking lot.

On-duty Flight Directors and two designated Backup Telemetry Operators are permitted to remain inside the hardened control room bunker only if an active orbital burn is in progress and abandoning the console would result in the loss of a spacecraft. Once the spacecraft is placed into Safe Mode, these personnel must evacuate immediately.

### 7.2 Medical Emergencies

Automated External Defibrillators (AEDs) and trauma first-aid kits are mounted on the wall outside the main breakroom on every floor. In the event of a severe medical emergency, dial the local emergency services number (112) first, and then notify the front desk security guard so they can escort paramedics through the perimeter gate.

## 8. Appendix: Quick Reference Glossary

**CDM (Conjunction Data Message):** A standardized message issued by space surveillance networks detailing a predicted close approach between two orbiting objects.

**DAM (Debris Avoidance Maneuver):** A planned thruster firing executed to alter a spacecraft's orbit and avoid a potential collision.

**ECI (Earth-Centered Inertial):** A coordinate frame with its origin at the center of the Earth that does not rotate with the Earth's surface.

**FDO (Flight Dynamics Officer):** The flight controller responsible for tracking a spacecraft's trajectory, calculating maneuvers, and monitoring orbital health.

**LEO (Low-Earth Orbit):** An Earth-centered orbit with an altitude generally below 2,000 kilometers.

**PRR (Payload Readiness Review):** A formal technical audit conducted 30 days prior to launch to verify that cargo meets all safety, mass, and electrical requirements.

**SCAPE (Self-Contained Atmospheric Protective Ensemble):** A fully encapsulated, pressurized hazmat suit worn by personnel handling toxic propellants.
