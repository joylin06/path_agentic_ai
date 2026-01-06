import os
from datetime import datetime

def send_email(email: str, subject: str, body: str, to_email: str):
    """
    Save an email in the recipient's folder inside the inbox.
    
    Parameters:
    - email: str, sender email
    - subject: str, subject of the email
    - body: str, email content
    - to_email: str, recipient email
    """
    inbox_dir = "inbox"
    # Create recipient folder if it doesn't exist
    recipient_folder = os.path.join(inbox_dir, to_email)
    os.makedirs(recipient_folder, exist_ok=True)
    
    # Create a unique filename using timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{subject.replace(' ', '_')}.txt"
    filepath = os.path.join(recipient_folder, filename)
    
    # Save the email content
    with open(filepath, "w") as f:
        f.write(f"From: {email}\n")
        f.write(f"To: {to_email}\n")
        f.write(f"Subject: {subject}\n\n")
        f.write(body)
    
    print(f"Email saved to {filepath}")

