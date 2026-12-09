# OCR archive: `old question.pdf`

Big Data Technologies, CT 765 07 (Elective II). Level BE, Programme BCT (2073 papers: BEX, BCT),
Year/Part IV/II, Full Marks 80, Pass Marks 32, 3 hrs.
Source: DOECE Mega Drive, `8th sem/Elective II/Big Data Technologies/old question.pdf`. Copy kept at
`Big Data/old question.pdf`.

4 pages, one paper per page, every page with a sloppy machine text layer. Transcribed 2026-12-09 from
RapidOCR drafts (`tools/ocr_page.py`, raw output in `ocr_raw/bd_old/`), cross-read against the text layer,
with the doubtful marks and the 2073 Magh Q4 table read from page-image crops. Every paper's marks
reconciled against Full Marks 80. Typos are kept verbatim (`Scoop and fiume`, `Cluak services`); a
question number or letter label the OCR lost is restored silently, and OCR-only garbling (`Whiat`,
`Explairi`, `do cument`) is corrected.

## Page order

| page | paper | exam | programme | sum of marks |
|---|---|---|---|---|
| p1 | 2075 Bhadra | Regular | BCT | 5+10+10+5+10+10+10+10+10 = 80 |
| p2 | 2074 Bhadra | Regular | BCT | 12+13+12+8+8+12+15 = 80 |
| p3 | 2073 Magh | New Back (2066 & Later Batch) | BEX, BCT | 8 × 10 = 80 |
| p4 | 2073 Bhadra | Regular | BEX, BCT | 8 × 10 = 80 |

All four print the same code, CT 765 07 (2073 Bhadra prints it `CT765.07`). No paper from 2076 onwards
is on the drive. This file holds no figures: the only non-text item, the 2073 Magh Q4 data, is a table
and is kept as one.

---

## p1 — 2075 Bhadra, Regular, BCT, CT76507

Attempt All questions.

1. Why distributed computing is necessary for big data? [5]
2. Define DFS. How client writes data in HDFS? Explain with the help of suitable block diagram. [10]
3. The data in big data warehouse is called hybrid data. Explain with suitable examples. [10]
4. How GFS differ from other File Systems? List out five distinct differences. [5]
5. What is the main role of GFS Master during read and write processes? How data and control messages flow in GFS architecture. Explain with suitable flow diagram. [10]
6. Map Reduce is the heart of Hadoop eco-system? Define work flow of Map reduce with suitable examples. [10]
7. Clock synchronization in DFS may be the big challenge. How this clock synchronization problem can be solved? [10]
8. Hbase, Cassandra and MongoDB are called column-oriented NoSQL database? How row-oriented database differ from column-oriented database? Explain with suitable examples. [10]
9. Write short notes on: [5×2]
   a) Scoop and fiume
   b) Zookeeper
   c) Oozie
   d) Pig and Hive
   e) Client-Server and Master-Slave architecture

**Defect note.** Q9 lists five notes under `[5×2]` and says neither "any two" nor "any five" (page image
checked). Read as five notes at 2 marks each, which is what the 80 total needs; the other reading, any two
at 5 each, also totals 10. The sorted documents give each note [2].

## p2 — 2074 Bhadra, Regular, BCT, CT76507

Attempt All questions. Q2 b) is **[5]** on the page image (the text layer reads `tsl`), which brings the
paper to 80 and chapter 2 to the 13 marks of the evaluation scheme.

1. a) Explain with example about the distributed system in Big Data. [8]
   b) What is the role of Data Scientist? [4]
2. a) Explain the architecture of Google File System (GFS). [8]
   b) What is availability and fault tolerance in Google File System? [5]
3. a) Explain in brief Data Flow technique of Map-Reduce Framework. [8]
   b) What is Optimization and Data Locality in Map Reduce? [4]
4. Differentiate between structured and unstructured data and discuss the Taxonomy of NoSQL. [8]
5. Explain the components of Indexing and searching. [8]
6. a) Explain in brief five daemons of Hadoop. [8]
   b) What is the role of Hadoop Distributed File System in Hadoop? [4]
7. Write short notes on: [5×3]
   i) Elastic Search
   ii) Hbase Architecture
   iii) Functional Programming

## p3 — 2073 Magh, New Back (2066 & Later Batch), BEX/BCT, CT76507

Attempt All questions. Q4 offers an OR; both alternatives are [10]. Q4 table, Q5 and Q7 marks read from
the page image.

1. Why do we need data analytics process? Explain the role of Distributed computing in Big data. [5+5]
2. Why do we have large and fixed sized Chunks in GFS? What can be the demerits of that design? [10]
3. How is MapReduce library designed to tolerate different machines (map/reduce nodes) failure while executing MapReduce job? [10]
4. For following data, list the input to/output from both the map and reduce functions for getting maximum marks of each college. [10]

   | Student Name | College Name | Final Marks in % |
   |---|---|---|
   | Ram | ABC | 70 |
   | Sita | ABC | 80 |
   | Hari | ABC | 60 |
   | Gita | XYZ | 90 |
   | Rita | XYZ | 80 |
   | Shyam | PQR | 90 |
   | Laxmi | PQR | 70 |
   | Gopal | PQR | 60 |

   OR

   What is the combiner function in mapreduce? Explain its purpose with suitable example. [10]
5. Explain the term NO-SQL. Explain CAP theorem with suitable block diagram. [3+7]
6. Describe the typical components involved in search application. [10]
7. What are different daemons in HADOOP cluster? Explain each in details. [3+7]
8. Write short notes on any two of following. [2×5]
   a) Shadow Master and Cluak services
   b) Analyzers available in Lucene
   c) Vertical and Horizontal Scalability

## p4 — 2073 Bhadra, Regular, BEX/BCT, CT765.07

Attempt All questions.

1. What are the current trends in big data analytics? What are the technical challenges and characteristics of big data? [10]
2. Explain the GFS Architecture. Why single master is not a bottleneck in GFS cluster. [5+5]
3. How does MAP-REDUCE work? Explain each step with suitable example. [5+5]
4. Discuss the architecture of Hbase in short. Explain eventual consistency and tunable consistency in context of Cassandra. [10]
5. Explain LUCENE architecture and its data indexing approach. [10]
6. What are the components of Hadoop? Explain each in brief. [10]
7. How do you find max and min occurrence of the words in a given text document. Explain. [10]
8. Write short notes on: (any two) [2×5]
   a) CAP theorem
   b) Role of Data Scientist in Big data
   c) Amazon cloud
