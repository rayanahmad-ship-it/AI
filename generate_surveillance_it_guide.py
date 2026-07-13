from pathlib import Path
from textwrap import dedent

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parent
PDF_PATH = ROOT / "surveillance_assistant_basis_of_it_guide.pdf"
MD_PATH = ROOT / "surveillance_assistant_basis_of_it_guide.md"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_sections():
    return [
        {
            "title": "Purpose of this guide",
            "paragraphs": [
                "This write-up focuses only on the Basis of Information Technology part of the Surveillance Assistant preparation. The official subject split shared in public prep material gives Basics of IT a dedicated 10 percent weight inside the 60 percent subject-specific area, so even a small number of correct IT answers can make a visible difference in the final merit position.",
                "Exact official past papers for every hiring round are not always available in one place. Because of that, this guide is built from three kinds of publicly visible signals: the Surveillance Assistant syllabus page, a circulated Surveillance Assistant sample paper, and closely related Lok Sewa style IT papers for assistant computer operator and IT assistant posts. When these materials are compared side by side, the same clusters appear again and again.",
                "The repeated clusters are computer fundamentals, hardware and peripherals, operating systems, file handling, memory and storage, internet and email, basic networking, cyber safety, MS Office, database basics, and practical digital-workflow knowledge. In short, most MCQs do not come from advanced programming. They usually come from simple but highly testable concepts that are easy to ask in one sentence.",
            ],
            "bullets": [
                "Study this document as an exam guide, not as a university textbook.",
                "High-yield topics are marked repeatedly because they produce short MCQs.",
                "For surveillance posts, digital-health context matters: safe data entry, records, reporting, dashboards, and basic system awareness.",
                "If you remember terms, functions, differences, examples, and common keyboard shortcuts, you can solve many questions quickly.",
            ],
        },
        {
            "title": "Public sources used to identify recurring topics",
            "paragraphs": [
                "The syllabus page for Surveillance Assistant shows a separate Basics of Information Technology section under the subject-specific part. The Surveillance Assistant sample paper publicly visible online leans more heavily toward surveillance, CCTV, and EHR, but it also confirms the role is tied to routine digital work and system use. Related Lok Sewa IT papers help identify the exact style of computer questions that usually repeat in clerical, assistant, operator, and technical support exams.",
                "The purpose of using nearby public-service IT papers is practical: when exam bodies test entry-level or assistant-level digital skills, they often reuse the same families of questions. Candidates are commonly asked about software types, operating system functions, storage devices, file extensions, switch versus hub, viruses, firewall, digital signature, spreadsheet references, charts, mail merge, and presentation features.",
            ],
            "bullets": [
                "Surveillance Assistant syllabus page: Basis of IT listed as a separate weight-bearing area.",
                "Surveillance Assistant sample paper: surveillance, CCTV, EHR, and monitoring context.",
                "Assistant Computer Operator paper: software, memory, files, mail merge, spreadsheets, OS tools, generations, virus, switch versus hub, digital signature, IP addressing.",
                "IT Assistant past paper: command line basics, DBMS, charts, tabs, OS versus application, storage, PING and IPCONFIG, phishing, DoS, firewall.",
            ],
        },
        {
            "title": "What kind of MCQs usually come from Basis of IT",
            "paragraphs": [
                "In entry-level IT sections, exam setters prefer short factual questions. They ask definitions, functions, differences, examples, full forms, category matching, device identification, shortcut keys, and real-world uses. The same idea is often repeated with different wording. For example, one paper may ask the brain of the computer, another may ask which unit performs arithmetic and logic, and another may ask which device controls all operations. All three are testing the CPU.",
                "Questions also come from practical office work. If a candidate will use a computer for records, reports, monitoring sheets, or communication, then the exam often includes Word, Excel, PowerPoint, internet usage, browser concepts, email etiquette, files and folders, printing, storage devices, and basic networking awareness. For surveillance work, the IT portion is usually functional rather than deeply technical.",
            ],
            "bullets": [
                "Definitions: hardware, software, OS, browser, database, virus, firewall.",
                "Differences: RAM vs ROM, OS vs application, switch vs hub, save vs save as.",
                "Examples: input devices, output devices, storage devices, file extensions.",
                "Functions: CPU, ALU, control unit, spreadsheet formula bar, taskbar, recycle bin.",
                "Practical commands and tools: copy, move, backup, disk cleanup, PING, IPCONFIG.",
                "Office productivity: mail merge, cell references, charts, slide transitions.",
                "Security: phishing, password strength, malware, digital signature, safe browsing.",
            ],
        },
        {
            "title": "Computer fundamentals",
            "paragraphs": [
                "A computer is an electronic device that accepts data as input, processes it according to instructions, stores the results, and produces output. Most MCQs from this area are very basic: full forms, characteristics, input-process-output cycle, and the meaning of terms like data, information, instruction, and program.",
                "Data means raw facts that may not yet be useful on their own. Information means processed, meaningful output that can support a decision. In a surveillance environment, case counts typed into a sheet are data; the weekly district trend report prepared from those counts is information.",
                "Common characteristics of a computer include speed, accuracy, diligence, storage capacity, versatility, automation, and reliability. Exam questions often ask which one is not a characteristic. Remember that a computer does not possess intelligence or judgment on its own; it follows instructions.",
                "Generations of computers can also appear in theory-style questions. First generation computers used vacuum tubes, second generation systems used transistors, third generation systems used integrated circuits, fourth generation systems used microprocessors, and modern systems emphasize very high integration, mobility, networking, and artificial intelligence support.",
            ],
            "bullets": [
                "Data = raw facts; information = processed and meaningful output.",
                "IPO cycle = Input, Process, Output; storage supports all three stages.",
                "The CPU is commonly called the brain of the computer.",
                "A computer is fast and accurate, but accuracy still depends on correct input and instructions.",
                "GIGO means Garbage In, Garbage Out.",
            ],
        },
        {
            "title": "Hardware and peripheral devices",
            "paragraphs": [
                "Hardware means the physical components of a computer system that can be seen and touched. These include the monitor, keyboard, mouse, motherboard, processor, RAM modules, hard disk, printer, scanner, speakers, cables, and ports. MCQs from this area usually ask for classification into input, output, storage, or processing devices.",
                "Input devices send data into the computer. Examples are keyboard, mouse, scanner, barcode reader, microphone, webcam, and touch screen. Output devices display or present the results of processing. Examples are monitor, printer, speakers, projector, and plotter. Some devices can act as both input and output depending on use, such as a touch screen.",
                "The central processing unit has two key logical parts that are commonly asked in exams: the Arithmetic Logic Unit, which performs calculations and logical comparisons, and the Control Unit, which coordinates all operations. Short questions may also ask about the motherboard, ports, and the difference between external and internal devices.",
                "For assistant-level exams, candidates should also know common types of printers and monitors. Laser printers are usually faster and more suitable for heavy office work than inkjet printers. LED and LCD monitors are thinner and use less power than CRT displays. These are the exact kinds of one-line comparative facts that become MCQs.",
            ],
            "bullets": [
                "Keyboard, scanner, mouse, and microphone are input devices.",
                "Monitor, printer, projector, and speaker are output devices.",
                "Hard disk, SSD, pen drive, memory card, CD, and DVD are storage devices.",
                "ALU performs arithmetic and logic operations.",
                "Control Unit manages and directs operations inside the computer.",
            ],
        },
        {
            "title": "Memory, storage, files, and extensions",
            "paragraphs": [
                "One of the most repeated exam areas is memory and storage. Primary memory is directly accessible by the CPU and includes RAM and ROM. Secondary storage is used for long-term data retention and includes hard disks, SSDs, optical discs, and flash drives.",
                "RAM is volatile, which means data is lost when power is turned off. ROM is non-volatile and stores permanent instructions required to start the computer. This difference is tested again and again. Exams also ask about capacity units such as bit, byte, kilobyte, megabyte, gigabyte, terabyte, and sometimes petabyte.",
                "A file is a named collection of data, while a folder is a container used to organize files and subfolders. A file extension identifies the format of the file and the application most likely to open it. Typical examples include .docx for Word, .xlsx for Excel, .pptx for PowerPoint, .pdf for portable document files, .jpg for images, .mp3 for audio, and .txt for plain text.",
                "Candidates should also understand common file operations: create, rename, copy, move, save, save as, delete, and restore from recycle bin. These look simple, but they are favored in MCQ papers because they reflect daily office use.",
            ],
            "bullets": [
                "RAM is volatile; ROM is non-volatile.",
                "1 byte = 8 bits.",
                "Hard disk and SSD are secondary storage devices.",
                "Save updates the same file; Save As creates a new name, location, or format.",
                "Deleted files may be restored from Recycle Bin unless permanently removed.",
            ],
        },
        {
            "title": "Software, operating system, and utilities",
            "paragraphs": [
                "Software means the set of programs and instructions that tell the hardware what to do. The broad classification usually tested is system software and application software. System software includes the operating system, device drivers, and utility programs. Application software includes Word processors, spreadsheets, browsers, media players, and hospital or reporting systems used by end users.",
                "The operating system is the most important system software. It manages hardware resources, files, memory, input-output devices, processes, security settings, and the user interface. Windows, Linux, macOS, and Android are common examples. Exam questions often ask which one is not an operating system.",
                "Utility programs help maintain the system. Examples include backup tools, disk cleanup, antivirus software, compression tools, file recovery utilities, and disk management tools. Some older papers also mention disk defragmenter. The exam usually tests the purpose of these tools rather than their deep technical functioning.",
                "A standard difference question is OS versus application program. The operating system creates the environment in which applications run. A spreadsheet or browser helps the user perform a particular task, but it depends on the operating system to access files, memory, display, and input devices.",
            ],
            "bullets": [
                "System software runs the system; application software helps the user perform tasks.",
                "Windows and Linux are operating systems; MS Word is an application program.",
                "Backup protects against accidental loss of data.",
                "Antivirus software detects, blocks, or removes malicious software.",
                "Disk Cleanup removes temporary or unnecessary files to free space.",
            ],
        },
        {
            "title": "Windows basics and keyboard shortcuts",
            "paragraphs": [
                "Many MCQs come from practical use of the Windows environment because most offices still operate with desktop-based interfaces. Candidates should know the desktop, taskbar, start menu, notification area, file explorer, control panel or settings, recycle bin, and search function.",
                "Keyboard shortcuts are high-value exam material because they are easy to ask and easy to mark. The examiner may ask directly or indirectly, for example by asking which shortcut copies selected text or which key refreshes a page. Candidates should memorize the most common combinations instead of trying to guess in the exam hall.",
                "Shortcuts are especially useful for fast digital work in surveillance offices where staff may need to enter data, switch between windows, search files, print, and prepare reports quickly. Even if only one or two shortcut questions appear, they are quick marks for prepared candidates.",
            ],
            "bullets": [
                "Ctrl+C = Copy",
                "Ctrl+V = Paste",
                "Ctrl+X = Cut",
                "Ctrl+S = Save",
                "Ctrl+P = Print",
                "Ctrl+Z = Undo",
                "Ctrl+Y = Redo",
                "Ctrl+A = Select all",
                "Alt+Tab = Switch between open windows",
                "F5 = Refresh",
                "Ctrl+F = Find",
            ],
        },
        {
            "title": "Internet, web, search, and email",
            "paragraphs": [
                "Internet questions are another dependable source of MCQs. Candidates should know the difference between the internet and the web, the meaning of browser, search engine, website, webpage, URL, download, upload, and hyperlink. The internet is the global network; the web is a service that works on top of that network.",
                "A browser is software used to access web pages. Examples include Chrome, Firefox, Edge, and Safari. A search engine is a web service used to locate information, such as Google or Bing. Many candidates confuse browser and search engine, which is exactly why this question keeps appearing in exams.",
                "Email remains important for official communication. Candidates should know common email fields such as To, CC, BCC, Subject, and Attachment. They should also understand simple email etiquette, especially writing a clear subject line, attaching correct documents, and avoiding unnecessary reply-all messages.",
                "For surveillance-related roles, internet usage is not only about browsing. It may include searching guidelines, downloading reporting formats, using online dashboards, joining meetings, checking portals, and communicating safely with supervisors. Therefore, practical internet awareness can appear in both direct IT questions and job-scenario questions.",
            ],
            "bullets": [
                "Browser opens websites; search engine helps find websites.",
                "URL stands for Uniform Resource Locator.",
                "Upload sends a file from local device to online system; download brings it back.",
                "CC shows copied recipients; BCC hides copied recipients from others.",
                "Attachments commonly include PDF, DOCX, XLSX, JPG, or ZIP files.",
            ],
        },
        {
            "title": "Networking basics",
            "paragraphs": [
                "Networking is one of the strongest recurring areas in public-service IT papers. The level is usually basic: types of networks, IP addressing, routers, switches, hubs, wireless communication, and simple diagnostic tools. A candidate is not expected to design a complex network, but should know the vocabulary and purpose of the main components.",
                "A network is a collection of connected devices that share information and resources. A LAN covers a small area such as an office. A MAN covers a city or large institutional area. A WAN covers a very large geographical area. The internet itself is the best-known example of a WAN.",
                "A switch connects devices in a network and forwards data more intelligently than a hub. A hub broadcasts data to all connected devices. A router connects different networks and helps traffic move between them, including from a local office network to the internet. A modem converts signals for internet connectivity.",
                "IP address questions are frequent. An IP address identifies a device on a network. Static IP addresses remain fixed, while dynamic addresses are assigned automatically and may change. Papers also sometimes ask the use of commands like PING, IPCONFIG, and TRACERT, which are common network troubleshooting tools.",
            ],
            "bullets": [
                "LAN = Local Area Network; WAN = Wide Area Network.",
                "Switch is generally smarter than hub for directing network traffic.",
                "Router connects networks; modem supports internet signal conversion.",
                "PING checks basic reachability between devices.",
                "IPCONFIG displays IP configuration information on many Windows systems.",
                "TRACERT shows the path packets take toward a destination.",
            ],
        },
        {
            "title": "Cybersecurity, malware, and safe digital behavior",
            "paragraphs": [
                "Security is now a regular part of assistant-level IT exams because nearly every office depends on computers, internet access, and digital records. Questions often ask for the meaning of virus, worm, trojan, malware, phishing, firewall, spam, password strength, and digital signature.",
                "Malware is a broad term for malicious software designed to damage, disrupt, spy on, or gain unauthorized access to a system. A virus usually attaches itself to a file or program and spreads when the host is executed. A worm spreads across networks on its own. A trojan appears legitimate but performs harmful actions after installation.",
                "Phishing is a social engineering attack that tricks users into revealing passwords, OTPs, bank details, or other confidential information. A firewall filters incoming and outgoing network traffic based on rules. Antivirus software focuses on detecting and removing malicious code. These distinctions are frequently tested.",
                "Digital signature questions are also common in public-service papers. In simple terms, a digital signature supports authenticity and integrity. It helps prove who sent the digital document and whether the content has been altered after signing. Even if the exam does not go deep into cryptography, candidates should know this functional meaning.",
                "In a surveillance or health-record environment, security also means respecting privacy. Candidates should never share passwords, should lock systems when leaving desks, should avoid unknown USB devices, and should follow authorized access rules for patient or facility information.",
            ],
            "bullets": [
                "Use strong passwords with length, variety, and uniqueness.",
                "Do not open suspicious attachments or unknown links.",
                "Keep antivirus and system updates enabled.",
                "A firewall filters network traffic; antivirus scans for malicious files.",
                "Digital signature supports authentication and data integrity.",
            ],
        },
        {
            "title": "MS Word essentials",
            "paragraphs": [
                "MS Word questions are highly testable because Word is used for official letters, minutes, notices, reports, and summaries. Examiners commonly ask about formatting, alignment, font, paragraph spacing, bullets, numbering, headers and footers, page orientation, tabs, footnotes, endnotes, and mail merge.",
                "Mail merge is a favorite paper topic. It allows one standard document, such as a letter or certificate, to be linked with a data source so the user can create many personalized copies automatically. If a public office needs to send the same notice to many recipients, mail merge saves time and reduces manual typing errors.",
                "Tabs, indentation, page setup, and review tools may also appear. Candidates should know the basic role of spelling and grammar check, track changes, find and replace, and print preview. Word questions usually test familiarity with daily work rather than advanced layout design.",
            ],
            "bullets": [
                "Bold, italic, underline, font size, and alignment are basic formatting tools.",
                "Header appears at the top of a page; footer appears at the bottom.",
                "Mail merge combines a main document with a data source.",
                "Footnote appears at the bottom of the page; endnote appears at the end of a document or section.",
                "Find and Replace saves time in editing repeated words or values.",
            ],
        },
        {
            "title": "MS Excel essentials",
            "paragraphs": [
                "Excel is one of the most important topics for a surveillance-support role because many offices still rely on spreadsheets for line lists, summaries, tallies, stock tracking, and KPI monitoring. Even a basic IT section may test spreadsheet terminology because it is practical and job-related.",
                "Candidates should know workbook, worksheet, row, column, cell, range, formula, function, chart, and fill handle. A formula usually begins with an equal sign. Common functions asked in exams include SUM, AVERAGE, MAX, MIN, and COUNT.",
                "Relative and absolute cell references are a repeated exam favorite. A relative reference changes when copied to another cell, while an absolute reference remains fixed and uses dollar signs, such as $A$1. This concept is important when the same formula must refer to one constant cell repeatedly.",
                "Charts are also important because they convert tabular data into visual summaries. Bar, column, line, and pie charts are common examples. Questions may ask which chart best shows trends over time or which chart is useful for proportions.",
            ],
            "bullets": [
                "Workbook contains worksheets.",
                "A cell is the intersection of a row and a column.",
                "Formulas start with =",
                "SUM adds values; AVERAGE calculates mean.",
                "Relative reference changes when copied; absolute reference remains fixed.",
                "Line charts are commonly used for trends over time.",
            ],
        },
        {
            "title": "MS PowerPoint essentials",
            "paragraphs": [
                "PowerPoint appears in many assistant and operator papers because public offices often need meeting presentations, training slides, and review summaries. Questions are normally simple: slides, layout, themes, transitions, animations, slide show, insert, design, and presentation views.",
                "A transition is an effect that occurs when moving from one slide to another. Animation affects objects inside the slide, such as text or images. This distinction appears in theory papers quite often because many candidates mix the two.",
                "Candidates should also know basic presentation good practice: readable fonts, limited text, consistent design, and purposeful charts. Even if these points are not directly asked as MCQs, they help in practical or descriptive questions.",
            ],
            "bullets": [
                "Transition = effect between slides.",
                "Animation = effect on an object inside a slide.",
                "Slide Show mode is used to present slides to an audience.",
                "Themes provide coordinated colors, fonts, and effects.",
                "Too much text reduces presentation clarity.",
            ],
        },
        {
            "title": "Database basics and digital records",
            "paragraphs": [
                "Database questions may appear directly or indirectly through digital records, EHR, or reporting systems. At a basic level, candidates should know database, DBMS, table, field, record, primary key, and relationship. A database stores structured data in an organized way for easy retrieval and management.",
                "A table stores data in rows and columns. A field is one type of information, such as age or district. A record is one complete row of related data about a person, event, or item. A primary key uniquely identifies a record. Relationships connect tables using shared fields.",
                "In digital-health work, the same logic is visible even when the user is not interacting with a traditional database interface. Patient registration systems, stock systems, dashboards, EHRs, and reporting tools all depend on structured fields and records. Because of this, database basics can be tested as part of general IT readiness.",
            ],
            "bullets": [
                "Database = organized collection of related data.",
                "DBMS = software used to create and manage databases.",
                "Field = attribute or column; record = row.",
                "Primary key uniquely identifies a record.",
                "Good data entry depends on accuracy, consistency, and completeness.",
            ],
        },
        {
            "title": "Basis of IT in surveillance-assistant work",
            "paragraphs": [
                "The Basis of IT section is not isolated from the job. A Surveillance Assistant may need to use computers for reporting, online forms, line lists, dashboard review, communication, records, document preparation, and safe storage of files. This is why the exam often favors practical digital literacy rather than advanced theory.",
                "Common workplace tasks include creating folders for weekly reports, naming files properly, attaching documents to email, using spreadsheets to enter counts, checking totals, preparing summary charts, downloading circulars or formats, and following safe password practices. A candidate who understands these tasks is better prepared for both MCQs and actual service.",
                "The job context also explains why the IT section overlaps with EHR and monitoring topics. Even if one question is officially placed under another syllabus heading, the expected competence is the same: accurate data entry, proper use of systems, respect for privacy, and ability to work with digital information efficiently.",
            ],
            "bullets": [
                "Know how to organize digital files by date, district, facility, or report type.",
                "Use clear file names and avoid duplicate versions.",
                "Check formulas before sharing Excel summaries.",
                "Never send sensitive data to unauthorized recipients.",
                "Back up important files and confirm attachments before sending.",
            ],
        },
        {
            "title": "High-frequency revision list",
            "paragraphs": [
                "The following one-line facts are worth revising repeatedly because they match the style of short MCQs. If you can answer these quickly, your Basis of IT section becomes much stronger. Try reading this page aloud and then testing yourself without looking.",
            ],
            "bullets": [
                "CPU = Central Processing Unit.",
                "ALU handles arithmetic and logical comparisons.",
                "RAM is volatile memory.",
                "ROM stores permanent startup instructions.",
                "1 byte = 8 bits.",
                "SSD is generally faster than a traditional hard disk.",
                "An operating system manages hardware and software resources.",
                "MS Word is a word processor; Excel is a spreadsheet application.",
                "Mail merge creates multiple personalized documents from one template.",
                "A formula in Excel begins with an equal sign.",
                "Absolute reference uses dollar signs, for example $B$2.",
                "Line charts are common for trends over time.",
                "Browser is software; search engine is a web service.",
                "URL means Uniform Resource Locator.",
                "Upload sends data outward to an online destination.",
                "Download copies data from online source to local device.",
                "LAN covers a small area such as an office.",
                "Router connects networks.",
                "Switch is preferred over hub in most modern LAN setups.",
                "PING checks network reachability.",
                "IPCONFIG displays IP configuration on many Windows systems.",
                "A firewall filters traffic; antivirus scans for malware.",
                "Phishing tries to trick users into revealing information.",
                "Digital signature supports authenticity and integrity.",
                "Recycle Bin temporarily stores deleted files.",
                "Ctrl+S saves, Ctrl+P prints, Ctrl+F finds.",
                "Transition affects a slide change; animation affects an object.",
                "Database tables contain fields and records.",
                "Primary key uniquely identifies a record.",
                "Good digital practice includes backups, strong passwords, and careful sharing.",
            ],
        },
    ]


def build_mcq_sets():
    return [
        {
            "title": "Mock Test 1: Fundamentals, hardware, memory, and files",
            "questions": [
                {
                    "q": "Which of the following is the best definition of a computer?",
                    "options": ["A machine that only prints documents", "An electronic device that accepts data, processes it, stores it, and gives output", "A system used only for internet browsing", "A device that works without instructions"],
                    "answer": "B",
                    "explanation": "A computer follows the input-process-output-storage cycle.",
                },
                {
                    "q": "Raw facts before processing are called:",
                    "options": ["Information", "Programs", "Data", "Instructions"],
                    "answer": "C",
                    "explanation": "Data becomes information after processing and interpretation.",
                },
                {
                    "q": "Which unit is commonly called the brain of the computer?",
                    "options": ["Printer", "CPU", "Monitor", "Scanner"],
                    "answer": "B",
                    "explanation": "The CPU controls processing and coordination.",
                },
                {
                    "q": "Which part of the CPU performs arithmetic and logical operations?",
                    "options": ["ALU", "Mouse", "ROM", "Cache cabinet"],
                    "answer": "A",
                    "explanation": "ALU stands for Arithmetic Logic Unit.",
                },
                {
                    "q": "Which of the following is NOT an input device?",
                    "options": ["Keyboard", "Scanner", "Monitor", "Mouse"],
                    "answer": "C",
                    "explanation": "A monitor is an output device.",
                },
                {
                    "q": "Which of the following is an output device?",
                    "options": ["Microphone", "Printer", "Barcode reader", "Joystick"],
                    "answer": "B",
                    "explanation": "Printers present processed output in hard copy form.",
                },
                {
                    "q": "Hardware refers to:",
                    "options": ["Programs and instructions", "Physical components of a computer", "Only internet services", "Only memory chips"],
                    "answer": "B",
                    "explanation": "Hardware includes visible and touchable computer parts.",
                },
                {
                    "q": "Which of the following is secondary storage?",
                    "options": ["RAM", "ROM", "SSD", "Register"],
                    "answer": "C",
                    "explanation": "SSD stores data permanently as secondary storage.",
                },
                {
                    "q": "Which memory loses its contents when power is turned off?",
                    "options": ["ROM", "RAM", "DVD", "Hard disk"],
                    "answer": "B",
                    "explanation": "RAM is volatile memory.",
                },
                {
                    "q": "ROM is mainly used to store:",
                    "options": ["Temporary calculations", "Permanent startup instructions", "Internet history only", "Random user notes"],
                    "answer": "B",
                    "explanation": "ROM keeps essential instructions used during boot.",
                },
                {
                    "q": "1 byte is equal to:",
                    "options": ["2 bits", "4 bits", "8 bits", "16 bits"],
                    "answer": "C",
                    "explanation": "A byte contains 8 bits.",
                },
                {
                    "q": "Which storage unit is larger?",
                    "options": ["MB", "KB", "GB", "Byte"],
                    "answer": "C",
                    "explanation": "Gigabyte is larger than megabyte and kilobyte.",
                },
                {
                    "q": "A folder is used to:",
                    "options": ["Increase internet speed", "Organize files and subfolders", "Replace RAM", "Scan for viruses automatically"],
                    "answer": "B",
                    "explanation": "Folders help arrange digital files systematically.",
                },
                {
                    "q": "Which of the following is the most common extension for a Word document?",
                    "options": [".xlsx", ".docx", ".pptx", ".mp3"],
                    "answer": "B",
                    "explanation": ".docx is the modern default Word format.",
                },
                {
                    "q": "Which extension is associated with an Excel workbook?",
                    "options": [".xlsx", ".jpg", ".txt", ".wav"],
                    "answer": "A",
                    "explanation": ".xlsx is the standard Excel workbook extension.",
                },
                {
                    "q": "Which extension is usually used for a PowerPoint presentation?",
                    "options": [".pptx", ".pdf", ".accdb", ".png"],
                    "answer": "A",
                    "explanation": ".pptx is a PowerPoint presentation file.",
                },
                {
                    "q": "Which action makes a duplicate of a file in another location while keeping the original?",
                    "options": ["Move", "Rename", "Copy", "Delete"],
                    "answer": "C",
                    "explanation": "Copy creates another instance and preserves the original.",
                },
                {
                    "q": "Which command changes the location of a file and usually removes it from the original location?",
                    "options": ["Paste", "Move", "Find", "Undo"],
                    "answer": "B",
                    "explanation": "Move transfers the file from one place to another.",
                },
                {
                    "q": "The difference between Save and Save As is that Save As:",
                    "options": ["Always deletes the original file", "Creates a new name, location, or format if needed", "Works only online", "Cannot be used after editing"],
                    "answer": "B",
                    "explanation": "Save As helps create another version of a file.",
                },
                {
                    "q": "Which of the following best describes GIGO?",
                    "options": ["Good internet gives output", "Garbage In, Garbage Out", "Graphics input, graphics output", "General information group office"],
                    "answer": "B",
                    "explanation": "Incorrect input leads to incorrect output.",
                },
                {
                    "q": "Which generation of computers used vacuum tubes?",
                    "options": ["First generation", "Second generation", "Third generation", "Fourth generation"],
                    "answer": "A",
                    "explanation": "Vacuum tubes were used in first generation computers.",
                },
                {
                    "q": "Transistors are associated mainly with which generation of computers?",
                    "options": ["First", "Second", "Third", "Fourth"],
                    "answer": "B",
                    "explanation": "Second generation computers replaced vacuum tubes with transistors.",
                },
                {
                    "q": "Which of the following is a pointing device?",
                    "options": ["Mouse", "Printer", "Speaker", "Projector"],
                    "answer": "A",
                    "explanation": "The mouse is used to point, click, and drag on screen.",
                },
                {
                    "q": "Which device is commonly used to convert paper documents into digital form?",
                    "options": ["Scanner", "Plotter", "Router", "Speaker"],
                    "answer": "A",
                    "explanation": "A scanner captures printed content digitally.",
                },
                {
                    "q": "Which of the following is a soft copy?",
                    "options": ["Printed report", "Photocopy", "Digital PDF file", "Stamp paper"],
                    "answer": "C",
                    "explanation": "Soft copy refers to a digital version of a document.",
                },
                {
                    "q": "What is the main advantage of SSD over a traditional hard disk in basic office use?",
                    "options": ["It prints faster", "It usually offers faster access speed", "It needs no electricity", "It works only on mobile phones"],
                    "answer": "B",
                    "explanation": "SSD gives faster read and write performance in most cases.",
                },
                {
                    "q": "Which of the following is NOT a storage device?",
                    "options": ["Pen drive", "DVD", "Monitor", "Memory card"],
                    "answer": "C",
                    "explanation": "Monitor is an output device, not storage.",
                },
                {
                    "q": "A file name extension helps the user identify:",
                    "options": ["The electricity source", "The file format or associated program", "The keyboard layout", "The monitor size"],
                    "answer": "B",
                    "explanation": "Extensions indicate the file type.",
                },
                {
                    "q": "When a deleted file remains temporarily recoverable, it is usually stored in:",
                    "options": ["Control Unit", "Recycle Bin", "Task Manager", "Clipboard"],
                    "answer": "B",
                    "explanation": "Recycle Bin stores deleted files until permanently removed.",
                },
                {
                    "q": "Which characteristic means a computer can perform repeated tasks without getting tired?",
                    "options": ["Diligence", "Emotion", "Creativity", "Fatigue"],
                    "answer": "A",
                    "explanation": "Diligence means the computer can repeat work consistently.",
                },
            ],
        },
        {
            "title": "Mock Test 2: Software, operating system, internet, and MS Office",
            "questions": [
                {
                    "q": "Software means:",
                    "options": ["Only keyboard and mouse", "Programs and instructions used by a computer", "Only internet cables", "Only data stored in RAM"],
                    "answer": "B",
                    "explanation": "Software includes operating systems, utilities, and applications.",
                },
                {
                    "q": "Which of the following is system software?",
                    "options": ["MS Word", "Windows", "PowerPoint slide", "JPEG image"],
                    "answer": "B",
                    "explanation": "Windows is an operating system, which is system software.",
                },
                {
                    "q": "Which of the following is application software?",
                    "options": ["Linux", "Windows", "MS Excel", "BIOS"],
                    "answer": "C",
                    "explanation": "MS Excel is used by the end user for spreadsheet work.",
                },
                {
                    "q": "The main function of an operating system is to:",
                    "options": ["Print money", "Manage hardware and software resources", "Replace all applications", "Create internet signals"],
                    "answer": "B",
                    "explanation": "The operating system manages resources and provides the platform for applications.",
                },
                {
                    "q": "Which of the following is NOT an operating system?",
                    "options": ["Linux", "macOS", "Oracle", "Windows"],
                    "answer": "C",
                    "explanation": "Oracle is primarily known as a database product/company name, not a general desktop OS.",
                },
                {
                    "q": "A utility program is mainly used to:",
                    "options": ["Play outdoor games", "Maintain or protect the computer system", "Replace the CPU", "Create internet towers"],
                    "answer": "B",
                    "explanation": "Utilities help with maintenance tasks such as cleanup, backup, or antivirus scanning.",
                },
                {
                    "q": "Which utility is used to protect files against malicious software?",
                    "options": ["Antivirus", "Calculator", "Paint", "Magnifier only"],
                    "answer": "A",
                    "explanation": "Antivirus software helps detect and remove malicious software.",
                },
                {
                    "q": "Which utility helps create a safety copy of data?",
                    "options": ["Backup", "Refresh", "Taskbar", "Clipboard"],
                    "answer": "A",
                    "explanation": "Backups are used for data recovery and safety.",
                },
                {
                    "q": "Which shortcut key is commonly used to save a file?",
                    "options": ["Ctrl+S", "Ctrl+P", "Ctrl+X", "Ctrl+L"],
                    "answer": "A",
                    "explanation": "Ctrl+S is the standard save shortcut.",
                },
                {
                    "q": "Which shortcut key is used to print a document in many applications?",
                    "options": ["Ctrl+R", "Ctrl+P", "Ctrl+W", "Ctrl+M"],
                    "answer": "B",
                    "explanation": "Ctrl+P opens the print command in many programs.",
                },
                {
                    "q": "Which shortcut key is most commonly used to find a word in a document?",
                    "options": ["Ctrl+F", "Ctrl+N", "Ctrl+T", "Ctrl+H only in every case"],
                    "answer": "A",
                    "explanation": "Ctrl+F opens the find function in many applications.",
                },
                {
                    "q": "Which key often refreshes a page or screen in Windows environments?",
                    "options": ["F5", "F1", "Esc", "Tab"],
                    "answer": "A",
                    "explanation": "F5 is widely used for refresh.",
                },
                {
                    "q": "A browser is:",
                    "options": ["A search engine", "Software used to open and view web pages", "A type of printer", "An antivirus rule"],
                    "answer": "B",
                    "explanation": "Browsers such as Chrome or Firefox display websites.",
                },
                {
                    "q": "Which of the following is a search engine?",
                    "options": ["Google", "Firefox", "Windows", "MS Word"],
                    "answer": "A",
                    "explanation": "Google is a search engine; Firefox is a browser.",
                },
                {
                    "q": "URL stands for:",
                    "options": ["Uniform Resource Locator", "Universal Record Link", "Unique Routing Logic", "Unified Resource Ledger"],
                    "answer": "A",
                    "explanation": "URL is the address used to locate resources on the web.",
                },
                {
                    "q": "Which action sends a file from your computer to an online platform?",
                    "options": ["Download", "Upload", "Print", "Defragment"],
                    "answer": "B",
                    "explanation": "Upload moves data outward from local device to remote system.",
                },
                {
                    "q": "Which email field keeps copied recipients hidden from other recipients?",
                    "options": ["CC", "BCC", "Subject", "To"],
                    "answer": "B",
                    "explanation": "BCC means blind carbon copy.",
                },
                {
                    "q": "Mail merge is used to:",
                    "options": ["Delete duplicate emails", "Create many personalized documents from one standard template", "Repair hardware", "Compress video files"],
                    "answer": "B",
                    "explanation": "Mail merge links a main document with a data source.",
                },
                {
                    "q": "Which of the following appears at the bottom of each page in a document?",
                    "options": ["Header", "Footer", "Ribbon", "Toolbar cable"],
                    "answer": "B",
                    "explanation": "Footer content appears at the bottom of the page.",
                },
                {
                    "q": "A footnote is usually placed:",
                    "options": ["At the end of the page", "At the start of the paragraph", "Inside the title bar", "In the spreadsheet formula bar"],
                    "answer": "A",
                    "explanation": "Footnotes usually appear at the bottom of the relevant page.",
                },
                {
                    "q": "In Excel, a workbook contains:",
                    "options": ["Only one chart", "Many worksheets", "Only one formula", "Only one row"],
                    "answer": "B",
                    "explanation": "A workbook can contain multiple worksheets.",
                },
                {
                    "q": "In Excel, a cell is formed by the intersection of:",
                    "options": ["A row and a column", "A file and a folder", "A slide and a note", "A title and a subtitle"],
                    "answer": "A",
                    "explanation": "Cells lie where rows and columns meet.",
                },
                {
                    "q": "An Excel formula usually begins with:",
                    "options": ["#", "=", "@", "%"],
                    "answer": "B",
                    "explanation": "The equal sign tells Excel a formula is being entered.",
                },
                {
                    "q": "Which function is used to add values in Excel?",
                    "options": ["COUNT", "MAX", "SUM", "LEFT"],
                    "answer": "C",
                    "explanation": "SUM is the standard function for addition.",
                },
                {
                    "q": "Which function returns the average of selected values?",
                    "options": ["AVERAGE", "MIN", "IF", "TODAY"],
                    "answer": "A",
                    "explanation": "AVERAGE calculates the arithmetic mean.",
                },
                {
                    "q": "A relative cell reference in Excel:",
                    "options": ["Never changes when copied", "Changes based on the new position", "Always uses dollar signs", "Can only be used in charts"],
                    "answer": "B",
                    "explanation": "Relative references adjust when copied to another cell.",
                },
                {
                    "q": "An absolute cell reference is commonly written using:",
                    "options": ["Brackets", "Dollar signs", "Quotation marks", "Backslashes"],
                    "answer": "B",
                    "explanation": "Absolute references use dollar signs like $A$1.",
                },
                {
                    "q": "Which chart type is commonly used to show trends over time?",
                    "options": ["Line chart", "Pie chart only", "Table of contents", "Footer chart"],
                    "answer": "A",
                    "explanation": "Line charts are effective for time-based trends.",
                },
                {
                    "q": "In PowerPoint, a transition is:",
                    "options": ["An effect between slides", "An effect on a selected word inside a slide", "A spreadsheet formula", "A database key"],
                    "answer": "A",
                    "explanation": "Transitions occur during movement from one slide to another.",
                },
                {
                    "q": "In PowerPoint, animation affects:",
                    "options": ["Only the printer", "Objects inside the slide", "Internet speed", "File compression format only"],
                    "answer": "B",
                    "explanation": "Animations are applied to text, shapes, pictures, or charts within a slide.",
                },
            ],
        },
        {
            "title": "Mock Test 3: Networking, cybersecurity, database, and surveillance IT context",
            "questions": [
                {
                    "q": "A network is best described as:",
                    "options": ["A single isolated computer only", "A set of connected devices that share resources and data", "A printer with many pages", "A type of monitor"],
                    "answer": "B",
                    "explanation": "Networks enable communication and resource sharing.",
                },
                {
                    "q": "LAN stands for:",
                    "options": ["Large Access Node", "Local Area Network", "Linked Analog Network", "Logical Address Number"],
                    "answer": "B",
                    "explanation": "LAN covers a relatively small area like an office.",
                },
                {
                    "q": "WAN stands for:",
                    "options": ["Wide Area Network", "Wireless Access Name", "Web Area Node", "Wired Analog Net"],
                    "answer": "A",
                    "explanation": "WAN covers very large geographical areas.",
                },
                {
                    "q": "Which device connects different networks and directs traffic between them?",
                    "options": ["Router", "Mouse", "Speaker", "Plotter"],
                    "answer": "A",
                    "explanation": "Routers forward packets between networks.",
                },
                {
                    "q": "Which device is generally smarter than a hub for sending data to the correct destination in a LAN?",
                    "options": ["Switch", "Projector", "Scanner", "Monitor"],
                    "answer": "A",
                    "explanation": "Switches forward traffic more selectively than hubs.",
                },
                {
                    "q": "A hub typically sends received data:",
                    "options": ["Only to the correct device", "To all connected ports", "Only to the printer", "Only to the internet"],
                    "answer": "B",
                    "explanation": "A hub broadcasts to all connected devices.",
                },
                {
                    "q": "An IP address is used to:",
                    "options": ["Identify a device on a network", "Charge a battery", "Increase RAM", "Format a report"],
                    "answer": "A",
                    "explanation": "IP addresses identify devices in network communication.",
                },
                {
                    "q": "A static IP address:",
                    "options": ["Changes every second", "Is generally fixed unless manually changed", "Exists only in mobile apps", "Cannot be used in offices"],
                    "answer": "B",
                    "explanation": "Static IP addresses remain stable until changed deliberately.",
                },
                {
                    "q": "Which command is commonly used to test reachability of another device?",
                    "options": ["PING", "PAINT", "PRINT", "PIVOT"],
                    "answer": "A",
                    "explanation": "PING checks basic network connectivity.",
                },
                {
                    "q": "IPCONFIG is commonly used to:",
                    "options": ["View IP configuration details", "Edit images", "Compress folders", "Scan paper documents"],
                    "answer": "A",
                    "explanation": "IPCONFIG displays IP and network settings on many Windows systems.",
                },
                {
                    "q": "TRACERT is used to:",
                    "options": ["Track the route taken toward a destination", "Erase folders permanently", "Change wallpaper", "Install fonts"],
                    "answer": "A",
                    "explanation": "TRACERT shows the path packets take across networks.",
                },
                {
                    "q": "Malware is:",
                    "options": ["A useful spreadsheet tool", "A broad term for malicious software", "A printer cartridge", "A network cable type"],
                    "answer": "B",
                    "explanation": "Malware includes viruses, worms, trojans, and related threats.",
                },
                {
                    "q": "A computer virus usually:",
                    "options": ["Improves battery life", "Attaches to a file or program and spreads when run", "Stores patient records safely", "Acts only as a web browser"],
                    "answer": "B",
                    "explanation": "Viruses typically require a host file or program.",
                },
                {
                    "q": "Phishing is best described as:",
                    "options": ["A way to repair hardware", "A trick to steal information through fake messages or sites", "A type of monitor screen", "A spreadsheet chart"],
                    "answer": "B",
                    "explanation": "Phishing uses deception to capture confidential data.",
                },
                {
                    "q": "A firewall is mainly used to:",
                    "options": ["Filter network traffic according to rules", "Print color documents", "Increase speaker volume", "Create presentation themes"],
                    "answer": "A",
                    "explanation": "Firewalls help control and secure network traffic.",
                },
                {
                    "q": "Which practice is best for password safety?",
                    "options": ["Use the same short password everywhere", "Share your password with colleagues", "Use a strong unique password and keep it private", "Write it openly on the monitor"],
                    "answer": "C",
                    "explanation": "Strong, unique, private passwords reduce risk.",
                },
                {
                    "q": "A digital signature primarily supports:",
                    "options": ["Paper filing", "Authentication and integrity", "Screen brightness", "Audio recording"],
                    "answer": "B",
                    "explanation": "It helps confirm sender identity and detect tampering.",
                },
                {
                    "q": "DBMS stands for:",
                    "options": ["Digital Backup Management Service", "Database Management System", "Data Browser Mail Setup", "Distributed Binary Memory Sheet"],
                    "answer": "B",
                    "explanation": "DBMS software is used to create and manage databases.",
                },
                {
                    "q": "In a database table, a field is similar to a:",
                    "options": ["Column", "Printer tray", "Network router", "Slide theme"],
                    "answer": "A",
                    "explanation": "Fields store one category or attribute of data.",
                },
                {
                    "q": "In a database table, a record is similar to a:",
                    "options": ["Row", "Shortcut key", "Search engine", "Monitor frame"],
                    "answer": "A",
                    "explanation": "A record is one full row of related values.",
                },
                {
                    "q": "A primary key is used to:",
                    "options": ["Decorate a report", "Uniquely identify a record", "Increase internet speed", "Encrypt the monitor"],
                    "answer": "B",
                    "explanation": "Primary keys prevent ambiguity between records.",
                },
                {
                    "q": "Which of the following is the best example of good data-entry practice?",
                    "options": ["Entering values without checking", "Using inconsistent spellings for the same item", "Reviewing accuracy before saving", "Skipping mandatory fields"],
                    "answer": "C",
                    "explanation": "Accurate and consistent entry improves reporting quality.",
                },
                {
                    "q": "In a surveillance office, spreadsheets are commonly used for:",
                    "options": ["Cooking recipes only", "Line lists, tallies, and summary tables", "Repairing keyboards", "Replacing antivirus software"],
                    "answer": "B",
                    "explanation": "Spreadsheets are practical for counts, lists, and summaries.",
                },
                {
                    "q": "Which of the following best protects sensitive digital records?",
                    "options": ["Sharing files through any public account", "Using authorized access and proper passwords", "Leaving systems unlocked", "Using unknown USB drives"],
                    "answer": "B",
                    "explanation": "Access control and secure handling are essential for privacy.",
                },
                {
                    "q": "The safest action when receiving an unexpected attachment from an unknown sender is to:",
                    "options": ["Open it immediately", "Forward it to everyone", "Avoid opening it and verify first", "Rename it and run it"],
                    "answer": "C",
                    "explanation": "Unknown attachments can contain malware or phishing attempts.",
                },
                {
                    "q": "If a computer user wants to keep an extra safety copy of weekly reports, the best concept is:",
                    "options": ["Backup", "Wallpaper", "Transition", "Tab stop"],
                    "answer": "A",
                    "explanation": "Backups protect against accidental loss or corruption.",
                },
                {
                    "q": "Which action helps avoid confusion when handling many versions of the same report?",
                    "options": ["Using vague names like final2newlatest", "Using clear file names with date or version", "Saving every file in one random folder", "Deleting all older drafts without review"],
                    "answer": "B",
                    "explanation": "Clear version naming improves organization and traceability.",
                },
                {
                    "q": "Which of the following best describes a browser in surveillance or reporting work?",
                    "options": ["A tool used to access web-based portals and dashboards", "A replacement for the CPU", "A type of scanner only", "A keyboard shortcut"],
                    "answer": "A",
                    "explanation": "Browsers are used to open online systems, portals, and dashboards.",
                },
                {
                    "q": "Which statement about email attachments is most correct?",
                    "options": ["Attachments never need checking", "It is good practice to confirm the correct file is attached before sending", "Only images can be attached", "Attachments automatically encrypt themselves"],
                    "answer": "B",
                    "explanation": "Verification prevents wrong-file and missing-file mistakes.",
                },
                {
                    "q": "Which of the following is the best reason to learn basic IT for a Surveillance Assistant exam?",
                    "options": ["Because the job may involve digital records, reporting, communication, and secure data handling", "Because the job requires software engineering", "Because only programming matters", "Because theory is more important than practical work"],
                    "answer": "A",
                    "explanation": "The role depends on day-to-day digital literacy and disciplined system use.",
                },
            ],
        },
    ]


def build_markdown(sections, mcq_sets):
    lines = [
        "# Surveillance Assistant Exam Preparation: Basis of IT",
        "",
        "## Past-paper-oriented study guide and MCQ practice",
        "",
        "This PDF-length guide was prepared to match the Basis of Information Technology portion of the Surveillance Assistant subject-specific paper. It is informed by a public syllabus page, a circulated Surveillance Assistant sample paper, and recurring themes from closely related Lok Sewa style IT papers.",
        "",
        "### Public references used",
        "",
        "1. Surveillance Assistant syllabus page listing Basics of IT under the subject-specific section: https://pastpaperspdf.com/surveillance-assistant-syllabus/",
        "2. Surveillance Assistant sample paper showing the wider digital context of the role: https://www.scribd.com/document/929811739/Surveillance-Assistant-Sample-Paper-100-MCQs-Final-Complete",
        "3. Assistant Computer Operator past paper with topics such as software, memory, files, mail merge, OS tools, virus, networking, digital signature, and IP addressing: https://sarkarijagir.com/assistant-computer-operator-question-paper-2082/",
        "4. IT Assistant past paper with operating system, DBMS, command line, charting, tabs, PING, IPCONFIG, phishing, DoS, and firewall topics: https://sarkarijagir.com/national-human-right-commission-it-assistant-past-question-2083/",
        "",
        "### Important note",
        "",
        "Exact official past papers are not always centrally available. This guide therefore focuses on recurring and likely MCQ areas rather than claiming a single official question bank.",
        "",
    ]

    for section in sections:
        lines.extend([f"## {section['title']}", ""])
        for paragraph in section["paragraphs"]:
            lines.extend([paragraph, ""])
        bullets = section.get("bullets", [])
        for bullet in bullets:
            lines.append(f"- {bullet}")
        if bullets:
            lines.append("")

    lines.extend(["## Practice section", ""])
    for mcq_set in mcq_sets:
        lines.extend([f"### {mcq_set['title']}", ""])
        for idx, q in enumerate(mcq_set["questions"], start=1):
            lines.append(f"**Q{idx}. {q['q']}**")
            lines.append("")
            for label, option in zip(("A", "B", "C", "D"), q["options"]):
                lines.append(f"- {label}. {option}")
            lines.append("")

    lines.extend(["## Answer key with short explanations", ""])
    global_index = 1
    for mcq_set in mcq_sets:
        lines.extend([f"### {mcq_set['title']}", ""])
        for q in mcq_set["questions"]:
            lines.append(f"{global_index}. **{q['answer']}** - {q['explanation']}")
            global_index += 1
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def make_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="GuideTitle",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#103a5c"),
            spaceAfter=12,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideSubTitle",
            parent=styles["Heading2"],
            fontName="Helvetica",
            fontSize=11.5,
            leading=15,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#334155"),
            spaceAfter=16,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideH1",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=18,
            textColor=colors.HexColor("#0f172a"),
            spaceBefore=12,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideH2",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12.5,
            leading=15,
            textColor=colors.HexColor("#1d4ed8"),
            spaceBefore=8,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.2,
            leading=14,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideSmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#475569"),
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideQuestion",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10.3,
            leading=13.8,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideOption",
            parent=styles["BodyText"],
            leftIndent=14,
            firstLineIndent=-10,
            fontName="Helvetica",
            fontSize=9.7,
            leading=12.6,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GuideAnswer",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.8,
            leading=12.8,
            leftIndent=8,
            textColor=colors.HexColor("#0f172a"),
            spaceAfter=6,
        )
    )
    return styles


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
    canvas.line(doc.leftMargin, height - 1.2 * cm, width - doc.rightMargin, height - 1.2 * cm)
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#475569"))
    canvas.drawString(doc.leftMargin, height - 0.95 * cm, "Surveillance Assistant: Basis of IT Guide")
    canvas.drawRightString(width - doc.rightMargin, 0.8 * cm, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(sections, mcq_sets):
    styles = make_styles()
    story = []

    story.append(Spacer(1, 1.5 * cm))
    story.append(Paragraph("Surveillance Assistant Exam Preparation", styles["GuideTitle"]))
    story.append(Paragraph("Basis of Information Technology", styles["GuideTitle"]))
    story.append(
        Paragraph(
            "Past-paper-oriented notes, recurring topic map, and MCQ practice",
            styles["GuideSubTitle"],
        )
    )
    story.append(
        Paragraph(
            "Prepared from publicly visible syllabus and related entry-level public-service IT paper patterns. The goal is to cover the areas from which MCQs most often come.",
            styles["GuideBody"],
        )
    )
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("Reference signals used", styles["GuideH2"]))
    refs = [
        "Surveillance Assistant syllabus page showing Basics of IT as a separate marked area: https://pastpaperspdf.com/surveillance-assistant-syllabus/",
        "Surveillance Assistant sample paper reflecting the digital work context of the role: https://www.scribd.com/document/929811739/Surveillance-Assistant-Sample-Paper-100-MCQs-Final-Complete",
        "Assistant Computer Operator paper covering software, memory, files, mail merge, OS tools, virus, switch versus hub, digital signature, and IP concepts: https://sarkarijagir.com/assistant-computer-operator-question-paper-2082/",
        "IT Assistant paper covering command line basics, DBMS, charts, tabs, OS versus application, storage, PING, IPCONFIG, phishing, DoS, and firewall: https://sarkarijagir.com/national-human-right-commission-it-assistant-past-question-2083/",
    ]
    story.append(
        ListFlowable(
            [ListItem(Paragraph(esc(item), styles["GuideBody"])) for item in refs],
            bulletType="bullet",
            start="circle",
            leftIndent=16,
        )
    )
    story.append(Spacer(1, 0.2 * cm))
    story.append(
        Paragraph(
            "Important note: exact official past papers are not always centrally available, so this guide prioritizes recurring and likely MCQ zones rather than claiming one official question bank.",
            styles["GuideSmall"],
        )
    )
    story.append(PageBreak())

    story.append(Paragraph("Part I: Topic notes and recurring MCQ areas", styles["GuideH1"]))
    for section in sections:
        story.append(Paragraph(esc(section["title"]), styles["GuideH2"]))
        for paragraph in section["paragraphs"]:
            story.append(Paragraph(esc(paragraph), styles["GuideBody"]))
        bullets = section.get("bullets", [])
        if bullets:
            story.append(
                ListFlowable(
                    [ListItem(Paragraph(esc(item), styles["GuideBody"])) for item in bullets],
                    bulletType="bullet",
                    start="circle",
                    leftIndent=18,
                )
            )
            story.append(Spacer(1, 0.08 * cm))

    story.append(PageBreak())
    story.append(Paragraph("Part II: Practice MCQs", styles["GuideH1"]))

    global_question = 1
    global_answers = []
    for mcq_set in mcq_sets:
        story.append(Paragraph(esc(mcq_set["title"]), styles["GuideH2"]))
        for local_idx, q in enumerate(mcq_set["questions"], start=1):
            story.append(
                Paragraph(
                    f"Q{global_question}. {esc(q['q'])}",
                    styles["GuideQuestion"],
                )
            )
            for label, option in zip(("A", "B", "C", "D"), q["options"]):
                story.append(Paragraph(f"{label}. {esc(option)}", styles["GuideOption"]))
            story.append(Spacer(1, 0.05 * cm))
            global_answers.append((global_question, q["answer"], q["explanation"]))
            global_question += 1
        story.append(PageBreak())

    story.append(Paragraph("Part III: Answer key with explanations", styles["GuideH1"]))
    for num, answer, explanation in global_answers:
        story.append(
            Paragraph(
                f"{num}. <b>{answer}</b> - {esc(explanation)}",
                styles["GuideAnswer"],
            )
        )

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.4 * cm,
    )
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)


def main():
    sections = build_sections()
    mcq_sets = build_mcq_sets()
    markdown = build_markdown(sections, mcq_sets)
    MD_PATH.write_text(markdown, encoding="utf-8")
    build_pdf(sections, mcq_sets)
    page_count = len(PdfReader(str(PDF_PATH)).pages)
    print(dedent(f"""
    Created:
      - {MD_PATH.name}
      - {PDF_PATH.name}
    Page count:
      - {page_count}
    """).strip())


if __name__ == "__main__":
    main()
