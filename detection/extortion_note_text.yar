rule Suspicious_Extortion_Note_Text
{
    meta:
        description = "Detects multiple common extortion-note phrases"
        author = "Cybersecurity Research Project"
        purpose = "Defensive text-pattern analysis"
        warning = "Heuristic rule; false positives are possible"

    strings:
        $phrase1 = "your files have been encrypted" ascii wide nocase
        $phrase2 = "pay the ransom" ascii wide nocase
        $phrase3 = "decrypt your files" ascii wide nocase
        $phrase4 = "contact us to recover" ascii wide nocase

    condition:
        2 of them
}
