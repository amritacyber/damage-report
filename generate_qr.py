import qrcode

# STEP 1: Define your URL (local or online once deployed)
url = "http://127.0.0.1:5000"  # For now, local. Replace after deployment

# STEP 2: Generate QR
qr = qrcode.make(url)

# STEP 3: Save to file
qr.save("qr_damage_report.png")

print("✅ QR code saved as qr_damage_report.png")
