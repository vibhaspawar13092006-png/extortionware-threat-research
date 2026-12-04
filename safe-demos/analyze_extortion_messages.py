# Safe Extortion Message Analyzer
# Defensive cybersecurity research demonstration

samples = [
    "Pay the ransom immediately to recover your files.",
    "Our legal department will take action unless you pay.",
    "Your confidential company documents will be published.",
    "Your account security update is ready."
]

indicators = {
    "Payment or ransom language": ["ransom", "pay", "payment"],
    "Legal pressure language": ["legal department", "legal action", "lawsuit"],
    "Data disclosure threats": ["published", "confidential documents"]
}

print("=" * 50)
print("SAFE EXTORTION MESSAGE ANALYZER")
print("=" * 50)

for number, message in enumerate(samples, start=1):
    findings = []
    text = message.lower()

    for category, keywords in indicators.items():
        if any(word in text for word in keywords):
            findings.append(category)

    print("\nSample:", number)
    print("Message:", message)

    if findings:
        for finding in findings:
            print("Warning:", finding)
    else:
        print("No configured warning indicators found.")

print("\nAnalysis completed.")
print("This is a basic defensive research demonstration.")
print("A warning does not prove malicious activity.")
