
import requests
import time

API_KEY = "a2aad83eb3379c9d87e13b812c883274063ac13b"

def verify_email(email):
    url = f"https://api.hunter.io/v2/email-verifier?email={email}&api_key={API_KEY}"
    resp = requests.get(url)
    if resp.status_code != 200:
        return "Error", "N/A"
    data = resp.json()
    status = data.get("data", {}).get("result", "Unknown")
    score = data.get("data", {}).get("score", "N/A")
    return status, score

def fetch_domain_data(domain):
    url = f"https://api.hunter.io/v2/domain-search?domain={domain}&api_key={API_KEY}"
    resp = requests.get(url)
    if resp.status_code != 200:
        return [{
            "Company Name": domain,
            "Domain": "Error",
            "Email": f"Error {resp.status_code}",
            "Name": "N/A",
            "LinkedIn": "N/A",
            "Type": "N/A",
            "Department": "N/A",
            "Confidence": "N/A",
            "Verification Status": "N/A",
            "Verification Score": "N/A",
            "Source": "N/A"
        }]

    data = resp.json()
    emails = data.get("data", {}).get("emails", [])
    results = []

    for item in emails:
        email = item.get("value", "Not Found")
        first = item.get("first_name", "")
        last = item.get("last_name", "")
        full_name = f"{first} {last}".strip() if first or last else "N/A"
        linkedin = item.get("linkedin", "N/A")
        status, score = verify_email(email)
        time.sleep(1.5)  # to respect API rate limits

        results.append({
            "Company Name": domain,
            "Domain": data["data"].get("domain", "Not Found"),
            "Email": email,
            "Name": full_name,
            "LinkedIn": linkedin,
            "Type": item.get("type", "N/A"),
            "Department": item.get("department", "N/A"),
            "Confidence": item.get("confidence", "N/A"),
            "Verification Status": status,
            "Verification Score": score,
            "Source": ", ".join([src["uri"] for src in item.get("sources", [])]) or "N/A"
        })

    if not results:
        results.append({
            "Company Name": domain,
            "Domain": domain,
            "Email": "Not Found",
            "Name": "N/A",
            "LinkedIn": "N/A",
            "Type": "N/A",
            "Department": "N/A",
            "Confidence": "N/A",
            "Verification Status": "N/A",
            "Verification Score": "N/A",
            "Source": "N/A"
        })

    return results
