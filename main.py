
import pandas as pd
from modules.hunter_api import fetch_domain_data

def main():
    df = pd.read_csv("data/input_companies.csv")
    all_results = []

    for domain in df["Company Name"]:
        print(f"🔍 Searching: {domain}")
        records = fetch_domain_data(domain)
        all_results.extend(records)

    out_df = pd.DataFrame(all_results)
    out_df.to_excel("data/output_hunter_verified.xlsx", index=False)
    print("✅ Done. Check data/output_hunter_verified.xlsx")

if __name__ == "__main__":
    main()
