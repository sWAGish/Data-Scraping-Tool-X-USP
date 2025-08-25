# 📧 Wagish Data Scraping Tool (Hunter Email Finder & Verifier)

This is a Python-based data scraping and email enrichment tool developed by **Wagish Vatsa** during his internship at [USP Polymers LLP](https://usppolymers.in). It uses the **Hunter.io API** to automate professional email discovery, verification, and CRM-ready CSV export — helping businesses streamline their lead generation workflows.

---

## 🚀 Features

1. **Hunter Domain Search**  
   Automatically fetches emails associated with a given domain (e.g., `tcs.com`, `godrej.com`) using Hunter.io’s Domain Search API.

2. **Email Verification**  
   Uses Hunter’s Email Verifier API to check the deliverability status of each email (valid, invalid, unknown).

3. **Employee Name & Position Extraction**  
   Displays the name, job title (e.g., Manager, Director), and source type (personal/generic) for each email discovered.

4. **LinkedIn Profile Enrichment**  
   Fetches and includes the LinkedIn profile URL of each contact where available, aiding personalization.

5. **Clean Excel Output (CSV)**  
   Exports all results into a CRM-ready spreadsheet with the following columns:  
   `Domain | Email | Name | Position | LinkedIn Profile | Verification Status | Source Type`.

6. **Fully Automated Pipeline**  
   Just input the company domain list in a CSV (`input.csv`) and run the tool — it handles everything including API calls, verification, and output file generation (`output.csv`).

---

## 📂 Input Format

The input CSV should include a header like `domain` or `company_domain`. Example:

```csv
company_name,domain
TCS,tcs.com
Infosys,infosys.com



📤 Output Format

| Domain      | Email                                   | Name     | Position | LinkedIn Profile                                               | Verification Status | Source Type |
| ----------- | --------------------------------------- | -------- | -------- | -------------------------------------------------------------- | ------------------- | ----------- |
| tcs.com     | [john.d@tcs.com](mailto:john.d@tcs.com) | John Doe | Manager  | [https://linkedin.com/in/johnd](https://linkedin.com/in/johnd) | valid               | personal    |
| infosys.com | [hr@infosys.com](mailto:hr@infosys.com) |          | HR Dept  |                                                                | valid               | generic     |


🛠️ How to Use
1. Clone the repo

git clone https://github.com/sWAGish/wagish-data-scraping-tool.git
cd wagish-data-scraping-tool

2. Install dependencies

pip install -r requirements.txt

3. Setup your Hunter API Key

Get your API key from https://hunter.io

Create a .env file in the same directory and add: HUNTER_API_KEY=your_api_key_here

4. Add your input file

Place a CSV named input.csv with domain names.

5. Run the tool : python main.py

6. Check the output

The tool creates output.csv with enriched email data.

🧠 Future Enhancements
 Phone number enrichment via Clearbit or PDL

 Support for scraping Justdial & web contact pages

 Streamlit GUI version for non-technical users

 Auto-upload to Google Sheets or CRM

 Integrated WhatsApp number fetch from directory links

📄 License
MIT License. Free to use and modify. Please credit Wagish Vatsa if reused for academic or public purposes.
