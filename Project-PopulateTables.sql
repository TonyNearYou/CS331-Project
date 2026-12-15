USE SmartHomeHub;

INSERT INTO CUSTOMER(CID, CNAME, ADDRESS, EMAIL, ACTIVE)
VALUES 
(1, "Chriss Hansen", "123 Newark rd", "CR@mail.com", TRUE),
(2, "John Arbuckle", "290 Newark rd", "JA@mail.com", TRUE),
(3, "Patrick H", "1 Jersey rd", "PH@mail.com", TRUE),
(4, "Arnold S", "3 Newark rd", "AS@mail.com", TRUE),
(5, "John A", "290 Newark rd", "JA@gmail.com", TRUE),
(6, "Mansley J", "123 Newark rd", "MJ@mail.com", TRUE),
(7, "Funny V", "290 Wahington dr", "FV@mail.com", TRUE),
(8, "MJ", "423 broad st", "MJ@gmail.com", TRUE),
(9, "Nixon A", "213 MLK rd", "NA@mail.com", TRUE),
(10, "Annie A", "213 MLK rd", "AA@mail.com", TRUE);

INSERT INTO PLAN(PID, PNAME, COST)
VALUES
(1, "Basic", 4.99),
(2, "Enhanced", 14.99),
(3, "Pro", 24.99),
(4, "Enterprise", 40.99);

INSERT INTO HUB (HID, PID, CID, LOCATION, DATE) VALUES
(101, 4, 1, '123 Newark rd - Main', '2025-01-10'),
(102, 3, 1, '123 Newark rd - Garage', '2025-02-14'),
(103, 2, 2, '290 Newark rd', '2025-01-22'),
(104, 4, 3, '1 Jersey rd - Main', '2025-03-05'),
(105, 2, 3, '1 Jersey rd - Guest', '2025-04-12'),
(106, 1, 4, '3 Newark rd', '2025-02-01'),
(107, 3, 5, '290 Newark rd - Apt 2', '2025-05-18'),
(108, 2, 6, '123 Newark rd - Unit B', '2025-06-09'),
(109, 1, 7, '290 Washington dr', '2025-03-25'),
(110, 4, 8, '423 Broad st', '2025-01-30'),
(111, 2, 9, '213 MLK rd - Floor 1', '2025-04-02'),
(112, 3, 10, '213 MLK rd - Floor 2', '2025-07-11');

INSERT INTO RULE (RID, RNAME, HID) VALUES
(201, 'Night Security Lock', 101),
(202, 'Motion Front Light', 101),
(203, 'Garage Alert', 102),
(204, 'Eco Cooling', 103),
(205, 'Away Mode', 104),
(206, 'Morning Warmup', 107),
(207, 'Doorbell Record', 110),
(208, 'Low Battery Alert', 112);

INSERT INTO DEVICE (DID, HID, STATUS, CATEGORY, DEVNAME) VALUES
(1001, 101, 1, 'Security', 'Front Door Camera'),
(1002, 101, 1, 'Security', 'Front Door Lock'),
(1003, 101, 1, 'Climate', 'Main Thermostat'),
(1004, 101, 1, 'Lighting', 'Porch Light'),
(1005, 102, 1, 'Security', 'Garage Camera'),
(1006, 103, 1, 'Climate', 'Living Room Thermostat'),
(1007, 104, 1, 'Security', 'Backyard Camera'),
(1008, 104, 0, 'Security', 'Back Door Lock'),
(1009, 105, 1, 'Lighting', 'Guest Room Light'),
(1010, 106, 1, 'Energy', 'Smart Plug 1'),
(1011, 107, 1, 'Climate', 'Bedroom Thermostat'),
(1012, 108, 0, 'Lighting', 'Hallway Light'),
(1013, 110, 1, 'Security', 'Lobby Camera'),
(1014, 112, 1, 'Security', 'Side Door Lock');

INSERT INTO S_CAMERA (SCID, RESOLUTION, VIEWFIELD) VALUES
(1001, '4K', 160),
(1005, '1080p', 130),
(1007, '4K', 150),
(1013, '1080p', 140);

INSERT INTO S_LOCK (SLID, LOCKTYPE, BATTERYLEVEL) VALUES
(1002, 'Deadbolt', 85),
(1008, 'Keypad', 40),
(1014, 'Biometric', 15);

INSERT INTO THERMOSTAT (THID, MINTEMP, MAXTEMP) VALUES
(1003, 62, 76),
(1006, 65, 78),
(1011, 60, 74);

INSERT INTO TRIG (TID, COND, DID) VALUES
(301, 'Time >= 22:00', 1002),
(302, 'Motion Detected', 1001),
(303, 'Motion Detected', 1005),
(304, 'Temp > 78', 1006),
(305, 'Door Unlocked', 1008),
(306, 'Temp < 62', 1011),
(307, 'Motion Detected', 1013),
(308, 'Battery < 20', 1014);

INSERT INTO ACTION (AID, DID, ACTIONTYPE) VALUES
(401, 1002, 'Lock Door'),
(402, 1004, 'Turn On Light'),
(403, 1005, 'Start Recording'),
(404, 1006, 'Set Temp 72'),
(405, 1007, 'Start Recording'),
(406, 1011, 'Set Temp 70'),
(407, 1013, 'Start Recording'),
(408, 1014, 'Send Alert');

INSERT INTO EXECUTES (AID, RID) VALUES
(401, 201),
(402, 202),
(403, 203),
(404, 204),
(405, 205),
(406, 206),
(407, 207),
(408, 208);

INSERT INTO IS_ACTIVATED_BY (TID, RID) VALUES
(301, 201),
(302, 202),
(303, 203),
(304, 204),
(305, 205),
(306, 206),
(307, 207),
(308, 208);

INSERT INTO EVENT (EID, DID, TIMESTAMP, DESCRIPTION) VALUES
(1, 1001, '2026-01-12 08:15:00', 'Motion detected at front door'),
(2, 1001, '2026-01-15 19:30:00', 'Motion detected at front door'),
(3, 1001, '2026-02-03 21:00:00', 'Person detected'),
(4, 1001, '2026-03-10 07:45:00', 'Motion detected at front door'),
(1, 1002, '2026-01-12 22:00:00', 'Front door locked'),
(2, 1002, '2026-02-04 07:30:00', 'Front door unlocked'),
(3, 1002, '2026-03-01 22:00:00', 'Front door locked'),
(1, 1003, '2026-01-20 06:00:00', 'Heating started'),
(2, 1003, '2026-02-18 14:00:00', 'Target temp reached'),
(1, 1004, '2026-01-12 18:00:00', 'Porch light turned on'),
(2, 1004, '2026-02-14 23:00:00', 'Porch light turned off'),
(3, 1004, '2026-03-11 18:30:00', 'Porch light turned on'),
(1, 1005, '2026-02-01 12:10:00', 'Garage motion detected'),
(2, 1005, '2026-03-05 16:20:00', 'Garage door opened'),
(1, 1006, '2026-02-22 15:00:00', 'Cooling started'),
(1, 1007, '2026-01-25 03:15:00', 'Backyard motion detected'),
(2, 1007, '2026-03-08 02:40:00', 'Backyard motion detected'),
(1, 1008, '2026-02-10 09:00:00', 'Device went offline'),
(1, 1009, '2026-03-02 20:00:00', 'Guest light turned on'),
(1, 1010, '2026-01-19 11:00:00', 'High power usage alert'),
(2, 1010, '2026-03-14 13:00:00', 'Smart plug switched off'),
(1, 1011, '2026-02-28 06:30:00', 'Morning warmup triggered'),
(1, 1013, '2026-01-05 10:00:00', 'Lobby motion detected'),
(2, 1013, '2026-02-11 17:45:00', 'Lobby motion detected'),
(3, 1013, '2026-03-09 09:15:00', 'Lobby motion detected'),
(1, 1014, '2026-03-12 08:00:00', 'Low battery warning');

INSERT INTO READING (DID, READID, READSTATUS, VALUE, TIMESTAMP) VALUES
(1001, 1, 'Motion', 'Detected', '2026-03-12 08:00:00'),
(1001, 2, 'Motion', 'Clear', '2026-03-12 08:00:00'),
(1003, 1, 'Temperature', '68F', '2026-03-12 08:00:00'),
(1003, 2, 'Temperature', '71F', '2026-03-12 08:00:00'),
(1003, 3, 'Humidity', '45%', '2026-03-12 08:00:00'),
(1006, 1, 'Temperature', '75F', '2026-03-12 08:00:00'),
(1006, 2, 'Temperature', '72F', '2026-03-12 08:00:00'),
(1010, 1, 'Power', '120W', '2026-03-12 08:00:00'),
(1010, 2, 'Power', '85W', '2026-03-12 08:00:00'),
(1011, 1, 'Temperature', '64F', '2026-03-12 08:00:00'),
(1011, 2, 'Temperature', '70F', '2026-03-12 08:00:00'),
(1014, 1, 'Battery', '15%', '2026-03-12 08:00:00');