Final Year Project Report: Simple Client-Side Task Tracker

1. Introduction

1.1 Project Overview

This project, the "Simple Client-Side Task Tracker," aims to provide a lightweight, efficient, and dependency-free solution for personal task and goal management. Designed as a proof-of-concept for core web development capabilities, the system implements the essential Create, Read, Update, and Delete (CRUD) operations entirely within the client's browser environment. Adhering to the constraint of avoiding server-side technologies, this version utilizes the browser's native IndexedDB API for robust, asynchronous, and structured data persistence, simulating a genuine local database.

1.2 Problem Statement

Effective personal productivity requires a simple, readily accessible tool for managing daily tasks and long-term goals. Traditional solutions often involve complex setups or external dependencies. The goal of this project was to demonstrate that a powerful, persistent, and highly usable web application could be built and structured logically using only HTML, CSS, and vanilla JavaScript, utilizing the IndexedDB API as a modern replacement for server-side persistence.

1.3 Report Structure

This report details the project's system design, the functional three-script architectural model used, implementation specifics (particularly the IndexedDB integration), testing procedures, and potential avenues for future development.

2. System Analysis and Design

2.1 Functional Requirements (FR)

FR ID

Requirement Description

Status

FR01

Task Creation: The user must be able to add a new task via an input field.

Implemented

FR02

Task Listing: All tasks must be displayed and dynamically updated upon change.

Implemented

FR03

Task Completion: The user must be able to toggle a task's status between "complete" and "incomplete."

Implemented

FR04

Task Deletion: The user must be able to permanently remove a task.

Implemented

FR05

Data Persistence: Tasks must be saved and retrieved between browser sessions using a structured, asynchronous API.

Implemented

2.2 Non-Functional Requirements (NFR)

NFR ID

Requirement Description

Metric

NFR01

Usability: Intuitive and responsive interface.

Tailwind CSS, clear button icons.

NFR02

Performance: Task operations must be asynchronous and non-blocking.

Achieved via IndexedDB transactions.

NFR03

Structure: Code must follow a modular, three-part logical separation.

Achieved (Scripts 1, 2, and 3).

2.3 Technology Stack

Component

Technology

Role

Structure

HTML5

Defines the application's structure and elements.

Styling

Tailwind CSS CDN

Utility-first framework for responsive, modern aesthetics.

Logic

Vanilla JavaScript (ES6+ & Async/Await)

Handles all application logic, events, and asynchronous data flow.

Data Storage

IndexedDB API

Provides structured, asynchronous data persistence (the local database replacement).

2.4 Architectural Design: The Three-Script Model

The project architecture adheres to a basic Model-View-Controller (MVC)-like pattern, logically partitioned into three distinct JavaScript segments within the single HTML file:

Script Block

Architectural Role

Description & Mapping to Code

Script 1

Database Manager

Manages asynchronous connection, transactions, and CRUD operations with IndexedDB. Includes initDB(), getAllTasks(), putTask(), and deleteDbTask().

Script 2

Controller (Task Logic)

Contains the business rules for manipulating the data. Includes addTask(), toggleTaskCompletion(), and deleteTask(). These functions are now asynchronous.

Script 3

View (UI/Rendering Logic)

Responsible for generating the visual interface and handling user events. Includes createTaskElement(), renderTasks(), and setupEventListeners().

3. Implementation Details

3.1 Data Structure (Task Object)

Each task is represented as a JavaScript object. The id field serves as the key path (primary key) for the IndexedDB object store.

{
    id: 1720888200000, // Numerical ID (Timestamp) for IndexedDB KeyPath
    text: "Write the final year report.",
    completed: false,
    timestamp: "2024-07-13T10:30:00.000Z" // Index for potential sorting
}


3.2 Core Logic Implementation: IndexedDB Integration

Database Initialization (initDB)

The initDB function handles the asynchronous connection to the database. Critically, it uses the onupgradeneeded event to create the object store (tasks), which is equivalent to a table in a relational database, and defines id as the unique key path.

Asynchronous CRUD Operations

All data functions (getAllTasks, putTask, deleteDbTask) are wrapped in Promises to manage the asynchronous nature of IndexedDB transactions. This ensures the main application thread remains responsive while the database operations execute.

Task Management

The Controller functions (addTask, toggleTaskCompletion, deleteTask) were updated to use the async/await syntax to properly handle the Promises returned by the IndexedDB functions in Script 1. The renderTasks function is called only after a successful database write, ensuring the UI reflects the latest persistent state.

Rendering and Sorting

The renderTasks function now awaits the result of getAllTasks(). It then sorts the retrieved data (incomplete tasks first) before dynamically constructing the DOM elements.

4. Testing and Evaluation

4.1 Test Cases (Updated for IndexedDB)

Test Case

Procedure

Expected Result

Actual Result

T01

Add a task "Buy Milk".

Task appears at the top of the list after asynchronous database write.

Pass

T02

Click the complete button on "Buy Milk".

Task status is updated asynchronously; text is struck through and moved to the bottom.

Pass

T03

Refresh the browser page.

Task list is preserved perfectly via IndexedDB structured storage.

Pass

T04

Check developer tools to view DB.

A database named 'TaskTrackerDB' containing an object store 'tasks' exists.

Pass

T05

Delete a task.

Task is immediately removed from the list and the IndexedDB store.

Pass

4.2 Evaluation

The IndexedDB implementation successfully met all requirements, offering superior performance and structure compared to the previous localStorage design. The architecture effectively separated the complex asynchronous database handling (Script 1) from the synchronous business logic (Script 2) and UI layer (Script 3).

5. Conclusion and Future Work

5.1 Conclusion

The project successfully demonstrated a robust, client-side CRUD application using HTML, CSS, and vanilla JavaScript with the IndexedDB API. This design provides a strong technical foundation, proving the ability to manage complex asynchronous data transactions within a simple, modular architecture.

5.2 Future Enhancements

The project is now better positioned for expansion:

Server-Side Migration (True SQLite/Postgres): Migrate the IndexedDB logic to a REST API communicating with a server-side database (e.g., SQLite via Flask) to enable true multi-user access.

Advanced Querying: Utilize IndexedDB's indexing capabilities to implement sorting by creation time, due date (if added), or alphabetical order without requiring in-memory sorting.

Advanced Filtering: Implement UI controls (e.g., dropdowns) to filter tasks by completion status or priority level.

Data Modeling: Enhance the task data structure with priority levels and due dates to increase application utility.