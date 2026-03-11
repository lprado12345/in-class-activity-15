""1. Original Prompt:
My app is broken

Revised Prompt:
My Streamlit app crashes when I click submit after entering a URL. Please help me identify the issue, explain the likely cause, and provide corrected Python code with basic error handling.

2. Original Prompt:
I need to parse a dataset

Revised Prompt:
I need to parse a CSV dataset in Python using pandas. Please show me how to load the file, inspect the data, handle missing values, and calculate basic summary statistics.

3. Original Prompt:
Authentication isn’t working

Revised Prompt:
My authentication system is not working correctly in my Python application. Users cannot log in successfully. Please help me troubleshoot possible causes such as credential validation, session handling, and dependency issues, and provide improved example code.

4. Original Prompt:
I need to migrate to a new database

Revised Prompt:
I need to migrate my application from one database to another, such as SQLite to PostgreSQL. Please explain the steps for updating the connection, transferring data, testing functionality, and handling common migration problems.

Part 2
I reviewed the generated code to make sure it matched the assignment requirements. I checked that it used Streamlit, accepted one URL input, fetched webpage content, extracted readable text, displayed the first 200 characters, showed the total word count, and handled errors properly with `st.error()`.

Test: I tested the application using both a valid URL and an invalid URL. For a valid URL, the app displayed a text preview and word count. For an invalid URL, the app displayed an error message as expected.

Refine: I refined the code by making it cleaner and easier to read, keeping the interface minimal, adding timeout handling, and ensuring the extracted text was cleaned before counting words and displaying the preview.
