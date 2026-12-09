# OCR archive: `Telecommunication (EX703).pdf`

Telecommunication, EX 703 (old course; EG772EX on the oldest papers). Level BE, Programme BEX,
Year/Part IV/I, Full Marks 80, Pass Marks 32, 3 hrs. The 2076-curriculum BEI course moved it to IV/II.
Source: DOECE Mega Drive, `8th sem/Telecommunication/Telecommunication (EX703).pdf`. Copy kept at
`Telecom/Telecommunication (EX703).pdf`.

11 pages, one paper per page, every page with a sloppy machine text layer. Transcribed 2026-12-09 from
RapidOCR drafts (`tools/ocr_page.py`), with lines the draft lost taken from the text layer and the
2074 Ashwin Q4 tables read from a zoomed page image. Every paper's marks reconciled against Full
Marks 80. Typos are kept verbatim; a question number or letter label the OCR lost is restored silently.

## Page order

| page | paper | exam | sum of marks |
|---|---|---|---|
| p1 | 2074 Ashwin | Back | 10 × 8 = 80 |
| p2 | 2074 Chaitra | Regular | 10 × 8 = 80 |
| p3 | 2073 Shrawan | New Back | 10 × 8 = 80 |
| p4 | 2073 Chaitra | Regular | 80 |
| p5 | 2072 Kartik | New Back | 8 × 10 = 80 |
| p6 | 2072 Chaitra | Regular | 80 |
| p7 | 2071 Shrawan | New Back | 80 |
| p8 | 2071 Chaitra | Regular | 8 × 10 = 80 |
| p9 | 2070 Ashad | New Back | 80 |
| p10 | 2070 Chaitra | Regular | 80 |
| p11 | 2069 Chaitra | Regular | 80 |

Regular sat in Chaitra, Back in Shrawan/Ashad/Ashwin/Kartik. No figure needs cropping: the one
diagram-like item, the 2074 Ashwin Q4 trunk and connection-memory grid, is a table and is kept as one.

---

## p1 — 2074 Ashwin, Back, BEX, Ex703

Also `Telecommunication Old Question.pdf` p2. Attempt All questions.

1. What is Telecommunication? Experts say that Telecommunication is not a sporadic creation. It has come through an evolutionary process. Explain the historical background of telecommunication in Nepal since 1913 A.D. [8]
2. Explain with suitable diagram guided and unguided transmission media used in telecommunication. [8]
3. Explain multiplexing. Compare FDM, TDM and WDM with neat diagram. [2+6]
4. Design space switch with following input trunks, output trunks and connection memory. How many virtual paths are required in this switch? Write down each output channels of output trucks in time t0 to t3, with respect to decode logic. [5+1+2]

   Input Trunk

   | | I1 | | | | I2 | | | | I3 | | | | I4 | | | | I5 | | | |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | Channels | A4 | A3 | A2 | A1 | B4 | B3 | B2 | B1 | C4 | C3 | C2 | C1 | D4 | D3 | D2 | D1 | E4 | E3 | E2 | E1 |

   Connection Memory (Output Trunk O1 | O2 | O3 | O4, five bits each), feeding the Decode Logic

   | Time | O1 | O2 | O3 | O4 |
   |---|---|---|---|---|
   | t0 | 0 0 1 0 0 | 0 1 0 0 0 | 1 0 0 0 0 | 0 0 0 1 0 |
   | t1 | 1 0 0 0 0 | 0 0 1 0 0 | 0 1 0 0 0 | 0 0 0 0 1 |
   | t2 | 0 0 0 0 1 | 0 0 0 1 0 | 0 0 1 0 0 | 1 0 0 0 0 |
   | t3 | 0 1 0 0 0 | 1 0 0 0 0 | 0 0 0 1 0 | 0 0 1 0 0 |

5. What is signaling system? What is the reason behind the development of SS7? [2+6]
6. Define blockage, lost calls and grade of service in telephone traffic engineering. During a busy hour 800 calls were offered to a group of trunks and 50 calls were lost. If the average call duration was 3 minutes, find the traffic offered, carried traffic, lost traffic, GoS and duration of congestion. [2+6]
7. Standard are very important and critical in the systematic development of telecommunication sector. What are the strategic objectives in ITU-T activities to realize overall mission of the telecommunication standardization sector. [8]
8. Nepal Telecom offers a service that allows you to make a phone call from a PC to an ordinary phone. This means that voice call must pass through both the internet and through a telephone network. Discuss how this might be done. [8]
9. Explain adapting and non-adapting routing algorithms used in data communication. [8]
10. Write short notes on: [4+4]
    a) TST and STS
    b) Telephone numbering in PSTN

## p2 — 2074 Chaitra, Regular, BEX, Ex703

Attempt All questions.

1. What is Telecommunication according to CCITU, Geneva 1992? Experts say that Telecommunication is not a sporadic creation. It has come through an evolutionary process. Explain the historical background of telecommunication in Nepal since 1913 A.D. [8]
2. Differentiate between wireless and wired communication media with examples. Briefly explain four-wire transmission system and operation of hybrid. [3+5]
3. Why pulse stuffing is needed? Compare the light sources LED and LASER in telecommunications. [4+4]
4. What are the basic functions of a conventional exchange? Write economic and technical advantages of PCM switching compared to its analog switching. [4+4]
5. Describe common channel signaling system (SS7) protocol structure. [8]
6. Define and differentiate between GOS and Blocking probability in a loss system. Explain the national numbering planning according to E.164. [3+5]
7. What are the purpose of ITU? How is NTA helping in regulation and development of telecom in Nepal? Explain. [3+5]
8. Explain ISDN with different interfaces. Also mention its channels. [8]
9. On average, one call arrives every 5 seconds. During a period of 10 seconds, what is the probability that: [8]
   i) No call arrives?
   ii) One call arrives?
   iii) Two calls arrive?
   iv) More than two calls arrive?
10. Write short notes on: [4×2]
    a) ADSL
    b) Vertual-circuit network

## p3 — 2073 Shrawan, New Back (2066 & Later Batch), BEX, Ex703

Also `Telecommunication Old Question.pdf` p3. Attempt All questions.

1. Draw the switching hierarchy used in telecommunication switching system. Describe the working principle of Marconi's induction coil radio transmitter. [4+4]
2. What are the sources of attenuation and distortion? Explain with neat diagram. [8]
3. What is wave length division multiplexing? Explain its light sources characteristics and differentiate between it. [4+4]
4. What is the advantage of multi-stage switching system over single switching system? Explain TST switching with neat diagram and its blocking probability. [2+6]
5. What are advantages and issues of PCM switching when it compared with analog switching? Calculate and draw, How many cross points are found in three stages switching system, where as 3 stages array of 4 input lines and 5 second stages array. [3+5]
6. What is signaling connection control part? Explain its message structure. [2+6]
7. What are the formula uses in telecommunication traffic engineering decision tree? Describe the blocking formulas uses in infinites sources. [4+4]
8. What is queuing system in telecommunication? Explain characteristics of simple queuing systems with Kendall's rotation. [2+6]
9. What roles NTA plays in the development of telecommunication in Nepal. Describe E.164 for Nepal. [4+4]
10. What is soft switching? Describe its architecture functions and management. [2+6]

## p4 — 2073 Chaitra, Regular, BEX, EX703

Attempt All questions.

1. Classify various switching systems in telecommunication. Mention functions of digital switching system. [4+4]
2. Explain how hybrid transformer and balancing network together act as four wire / two wire termination set. How does it eliminate the singing problem? [6+2]
3. Differentiate between T1 and E1 systems used for TDM system showing different levels of multiplexing and data rates. [8]
4. Explain three different modes of dual-processor architecture used in an electronic switching system using centralized SPC. [8]
5. Describe CCS7 protocol stack. Why common channel is preferred over inchannel signaling? [6+2]
6. During the busy hour, 1200 calls were offered to a group of trunks and 6 calls were lost. The average call duration was 3 minutes. Find. [2+2+2+1+1]
   a) The traffic offered
   b) The traffic carried
   c) The traffic lost
   d) The GoS
   e) The total duration of % congestion
7. What is a space switch and time switch? How STS switch is differ then TST switch? Explain with telephone switching diagram. [8]
8. Explain national and international numbering plan with different types and examples in detail. [8]
9. Write the guidelines of CCITT used to measure busy hour in its recommendation E.600. What are function and duties of NTA? What are the sectors of ITU? [4+4]
10. Explain integrated service digital network. Mention types of ISDN channels. [6+2]

## p5 — 2072 Kartik, New Back (2066 & Later Batch), BEX, EX703

Attempt All questions.

1. Describe the roles and operations of an exchange. Write down the demerits of manual switching in telecommunication. [7+3]
2. In case of transmission media of radio signal what are guided and unguided media? Compare them also. [10]
3. What is digital carrier system? Discuss the advantages and disadvantages of various multiplexing techniques? [6+4]
4. Compare between TST and STS switch used in digital telephone exchange system. State the advantages and disadvantages of DTMF telephone set. [6+4]
5. What are message transfer parts? Write addressing of the signaling units. [6+4]
6. What is pure loss system? Explain Engset model. [4+6]
7. How Marconi's induction coil radio transmitters function as wireless technology? Differentiate between Mobile vs. Nomadic. Highlight the important features of Nepal Telecommunication Act 2053. [4+2+4]
8. Write short notes on: (any two) [5+5]
   a) IP switching
   b) ISDN
   c) DSL and ADSL

## p6 — 2072 Chaitra, Regular, BEX, Ex703

Also `Telecommunication Old Question.pdf` p4 and p5 (the same paper scanned twice). Attempt All questions.

1. Explain digital switching system. Mention functions of switching system in telecommunication. [8]
2. List the types of transmission media. Briefly explain four-wire transmission system and operation of hybrid. [2+6]
3. What is multiplexing? Why pulse stuffing is needed? Explain TDM of analog and digital sources and then show complete TDM PCM system with data rates. [2+2+4]
4. What is multistage switching? Describe the STS switching with neat diagram and its blocking probabilities. [2+6]
5. What are the basic switching functions? Calculate and draw, how many cross points are found in three stage switching system, where as 3 stage, array of 4 input lines and 4 second stages array. [3+5]
6. Why signaling is important in telecommunication system? Briefly explain SS7 protocol stack. [2+6]
7. What are the formulas used in telecommunication traffic engineering decision tree? Describe the blocking formulas uses in finites sources. [4+4]
8. What is pure loss system? Describe the teletraffic Binomial model. [2+6]
9. List the regulation of Nepal Telecommunications Authority. What are the basic charging plan needs for Telecommunication Company? [4+4]
10. Write short notes on: [2×4]
    a) ADSL
    b) ISDN

## p7 — 2071 Shrawan, New Back (2066 & Later Batch), BEX, Ex703

Attempt All questions. Marks checked against the page image (the draft read Q10 as [9]).

1. Describe briefly the major milestone in the evolution of telecommunication. [7]
2. Explain the subscriber loop or line plant in case of structure of a telephone office or exchange. [7]
3. Why multiplexing is needed in telecommunication? Describe wavelength division multiplexing in brief. [2+5]
4. What is the principle of time division switching? Describe the operation of time division space switch. [2+5]
5. What do you mean by combination switch? Explain the working principle of 3-stage combination switch with its block diagram. [2+6]
6. A group of 30 servers carry traffic of 15E. If the average duration of a call is 3 minute, determine the number of calls put through by a single server and group as a whole in 1 hour. [5]
7. What is the purpose of ITU (International Telecommunications Union)? Explain. [6]
8. Describe the interfaces available in ISDN. [5]
9. What is the significance of routing and flow control in data communication? Describe briefly about the dynamic routing. [2+2+3]
10. Explain the operation of ADSL showing modem connection and its topology. [6]
11. What do you understand by signaling? How channel associated signaling differs from channel signaling? Explain in brief. [2+5]
12. Write short note in numbering plan for land line telephone exchange. [8]

## p8 — 2071 Chaitra, Regular, BEX, Ex703

Also `Telecommunication Old Question.pdf` p6. Attempt All questions. Q7 prints no marks; the other seven
questions carry [10] each, so Q7 is [10] by Full Marks 80.

1. With a neat sketch of technical structure of a telephone office, explain the distribution plant. [10]
2. What is the difference between two and four wire communication? Describe the four wire communication. [4+6]
3. Compare and contrast among various multiplexing techniques used in telecommunication. [10]
4. What are principles of digital exchange? Describe non blocking switches with 3 stages switching matrix. [4+6]
5. What is signaling in communication system? Explain its forms and types in case of telecom network. [10]
6. A group of 25 servers carry traffic of 5E. If the average duration of a call is 4 minutes, determine the number of calls put through by a single server and group as a whole in 1 hour. [10]
7. Explain the purpose, duties and responsibilities of International Telecommunication Union (ITU). [10]
8. What are the ISDN service connections? Explain. [10]

## p9 — 2070 Ashad, New Back (2066 & Later Batch), BEX, Ex703

Also `Telecommunication Old Question.pdf` p8, whose OCR supplied Q3 (blank in this page's draft).
Attempt All questions. Q10 b) [12] checked against the page image.

1. What is telephone exchange? Describe the major types of telephone exchanges in brief. [3+4]
2. Define subscribe loop. Explain the subscribe loop system showing cable hierarchy for subscriber loops. [1+5]
3. Explain the European TDM system used in telecommunication system. [7]
4. Explain the working principle of a Digital Telephone Exchange. [10]
5. What Time (T) switch used in digital telephone exchange. [5]
6. Explain the major building blocks or parts used in SS7 network. Show the different links used in SS7 network also. [5+3]
7. Explain the major tasks and goals of traffic engineering in telecommunication along with different types of busy hour defined by CCITT in its recommendation E.600. [3+3]
8. A group of 30 servers carry traffic of 15E. If the average duration of a call is 3 minutes, determine the number of calls put through by a single server and group as a whole in 1 hour. [5]
9. Describe the charging plan used in a telephone network. [4]
10. Write short notes on:
    a) Nepal Tele Communications Authority (NTA) [4]
    b) IP Telephony or IP switching or VoIP (voice over internet protocol) [12]
    c) DSL (Digital Subscriber Line) [6]

## p10 — 2070 Chaitra, Regular, BEX, Ex703

Also `Telecommunication Old Question.pdf` p7 (exam type read from there; this page's cell is blank in the OCR).
Attempt All questions. Q10 is **[9+9]** on the page image; both OCR drafts misread it as [6+6], which
leaves the paper 6 marks short of 80.

1. Explain the role of Logic or digital electronics in upgrading the electromechanical switching system into digital switching system. [7]
2. Describe briefly the advantages of fiber optic cable over the copper cable. Advise suitable application of both the media. [4+3]
3. Explain FDM hierarchy. Describe T carrier system showing the frame structure of T1 level and different multiplexing levels with data rates. [3+5]
4. What are the drawbacks of ST and TS switch and how are they solved by STS switch? Explain. [2+2+4]
5. What is the advantage of common channel signaling system #7 (SS7)? Explain its working principle. [2+5]
6. A public call office (pco) is installed in a busy part of a town. 300 persons use the booth everyday. The average holding time for a call is 5 minutes. There is a suggestion from the public that another pco is required in the same locality as the waiting times are unduly long. Analysis the situation using M/M/1 queue and determine if the suggestion deserver serious consideration. [5]
7. Describe the role of Nepal Telecommunication Authority (NTA) for the development of telecommunication sector in Nepal. [4]
8. Define traffic intensity in telecommunication. Describe the measurement of traffic intensity in terms of CCS, CM and CS. [3+5]
9. What are the advantage and disadvantage of DTMF telephone set? Explain. [8]
10. Write short notes on: (any two) [9+9]
    i) IP Telephone System
    ii) DSL and ADSL
    iii) ISDN

## p11 — 2069 Chaitra, Regular, BEX, EX703

Also `Telecommunication Old Question.pdf` p9 and p11 (the same paper scanned twice). Attempt All questions.

1. Explain the evolution of Telecommunication. [8]
2. Explain the followings in case of telecommunications:
   a) Transmission of radio signal in twisted pair and coaxial cable [2]
   b) The role of characteristic impedance in the flow of radio signal from one equipment to another equipment [2]
   c) The role of Hybird transformer or circuit [2]
3. Explain the working principle of TDM. Describe T1 carrier system showing the frame structure and different multiplexing levels. [2+5]
4. Describe the different configurations of a dual processor architecture used in a digital or SPC exchange. [6]
5. What do you mean by S (space) and T (time) switches? Show that 3-stage STS or TST network can minimize the switching problems associated with 2-stage ST or TS network with their working models. [2+6]
6. What is common channel signaling? Explain the working principle of signaling system 7 (SS7). [2+6]
7. In case of telecommunications explain:
   a) The role of traffic engineering [9]
   b) Two methods of calculating traffic intensity [6]
8. Write the guidelines for transmission plan defined by CCITT in its recommendation Q.40. [4]
9. What is flow control in data communication network? Explain. [4]
10. Describe the basic services in ISDN with its architecture. [4+4]
11. Explain the operation of ADSL showing modem connection and its topology. [6]
