Module 4 Reflection
Take-away
Module 4 was mainly about understanding database integrity and how SQLite can enforce rules without relying on the application. I learned about the three layers of integrity: entity integrity, referential integrity and domain integrity. Through practical exercises, I understood how constraints such as PRIMARY KEY, FOREIGN KEY, CHECK, UNIQUE and NOT NULL help maintain reliable data.

Another important takeaway was understanding how UPSERT and triggers work. I learned that a database can automatically prevent duplicate records, generate alarms and record changes without requiring the application to perform these actions separately.
What was good?
I liked that this module allowed me to deliberately insert incorrect values into the database and observe how SQLite responded. Instead of simply learning about constraints theoretically, I was able to see the actual error messages and understand why certain values were rejected.

One of the things that surprised me the most was that the number of database rows remained at five even after one reading was removed from the CSV file. Initially, I expected the database to contain only four rows. However, I later understood that UPSERT only inserts new records or updates existing ones. It does not automatically delete records that are no longer present in the CSV file.

I also found the performance benchmark interesting because it allowed me to see the actual impact of triggers on database performance. Inserting 10,000 readings without the alarm trigger took 0.0318 seconds, while inserting them with the trigger took 0.0673 seconds. This helped me understand the trade-off between database automation and performance.
What was difficult, and where did I struggle?
One of the challenges I encountered was paying attention to the table names when executing SQL commands. After creating the constrained table called t_safe, I accidentally inserted the incorrect readings into the original table called t. This resulted in six rows being stored instead of the incorrect values being rejected. This mistake taught me the importance of carefully checking my SQL statements before executing them.

I also struggled with the Python ingestion script. At first, the program did not produce any output, and later I encountered a KeyError because my CSV file contained an empty line before the column headings. It was surprising how such a small formatting mistake could prevent the entire ingestion process from working.

Another challenge was understanding when to use the SQLite terminal and when to use the normal Windows terminal. I sometimes attempted to execute Python commands while still inside SQLite. I also discovered that some commands provided in the instructions, such as chmod, were intended for Linux and needed to be adapted for Windows.
Interaction with Peers and Instructor
The pod-study questions encouraged me to think more deeply about database integrity rather than simply executing the provided SQL commands. They helped me identify areas where I needed further clarification, particularly when working with constraints and triggers.

I also realised the importance of asking specific questions whenever I encounter an unexpected result. Instead of immediately assuming that something is wrong, I should first investigate why the database behaves in a particular way. My experience with UPSERT was a good example of this because what I initially thought was an error was actually the expected behaviour.
Conclusion
Overall, Module 4 helped me understand the importance of database integrity, automation and access control. I learned how constraints protect databases from invalid data, how UPSERT prevents duplicate records, how triggers automate database operations and how read-only connections prevent unwanted modifications.

Most importantly, this module taught me that getting an error is not always a bad thing. In some situations, an error is actually evidence that the database is functioning correctly and enforcing its rules.

Moving forward, I want to become more confident in identifying and resolving errors independently, paying closer attention to small details in my code and understanding why a database behaves in a particular way instead of simply focusing on completing the tasks.n
