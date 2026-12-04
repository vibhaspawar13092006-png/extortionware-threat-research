
# Safe Extortion Message Analyzer
# Educational defensive cybersecurity demonstration.
# Uses fictional sample messages only.

samples = [
    {
        "name": "Sample 1",
        "message": "Pay the ransom immediately to recover your files."
    },
    {
        "name": "Sample 2",
        "message": "Our legal department will take action unless you pay."
    },
    {
        "name": "Sample 3",
        "message": "Your confidential company documents will be published."
    },
    {
        "name": "Sample 4",
        "message": "Your account security update is ready."
    }
]

indicators = {
    "Payment or ransom language": [
        "ransom", "pay", "payment"
    ],
    "Legal pressure language": [
        "legal department", "legal action", "lawsuit"
    ],
    "Data disclosure threats": [
        "published", "release your files",
        "confidential documents"
    ]
}

print("=" * 55)
print("       SAFE EXTORTION MESSAGE ANALYZER")
print("=" * 55)

for sample in samples:
    message = sample["message"].lower()
    findings = []

    for category, keywords in indicators.items():
        if any(keyword in message for keyword in keywords):
            findings.append(category)

    print("\n" + sample["name"])
    print("Message:", sample["message"])

    if findings:
        print("Potential warning indicators:")
        for finding in findings:
            print("-", finding)
    else:
        print("No configured indicators detected.")

print("\n" + "=" * 55)
print("Analysis complete.")
print("This is a basic rule-based demonstration.")
print("A warning does not prove malicious activity.")
print("=" * 55)
