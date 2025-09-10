To enable the Google Drive API, follow these step-by-step instructions:

✅ Step-by-Step: Enable Google Drive API
🌐 1. Go to Google Cloud Console
👉 https://console.cloud.google.com/

🧰 2. Create or Select a Project
Click the project dropdown at the top left.

Choose an existing project or click “New Project” to create one.

🔌 3. Enable the Google Drive API
In the left sidebar, go to "APIs & Services" > "Library"

Search for "Google Drive API"

Click on it and click the “Enable” button

🔑 4. Create Service Account (for server-to-server access)
Go to "APIs & Services" > "Credentials"

Click “+ Create Credentials” > “Service Account”

Enter:

Name: e.g., bill-reader-agent

Description: Optional

Click “Create and Continue”

Skip the next two permission steps, just click "Done"

📁 5. Create and Download JSON Key
After creating the service account, click on its name.

Go to the “Keys” tab

Click “Add Key” > “Create new key”

Select JSON and click Create

A .json key file will download — save this securely

📌 This is the file you use in your app as service_account.json.

🤝 6. Share Drive Files or Folder With Service Account
Find the email address of the service account (something like bill-reader-agent@your-project.iam.gserviceaccount.com)

Go to Google Drive

Right-click the folder or file with your bills → Click “Share”

Add the service account email with Viewer access

🧪 7. Test API Access
Once all set up, you can run your app/script and it should be able to:

List files in Drive

Download PDF bills

Read and parse them


PLACE THE JSON FILE IN YOUR APP FOLDER 

1. 🔐 Get Your Service Account JSON File
Follow these steps:

Go to Google Cloud Console.

Navigate to your project.

Go to: APIs & Services → Credentials

Click "Create Credentials" → "Service Account"

After creating, go to the Keys tab.

Click "Add Key" → "Create new key" → JSON

It will download a file like: bill-agent-12345.json

2. 📁 Place the JSON File in Your App Folder
Rename the downloaded file to:
service_account.json

Move it to the same folder where streamlit_app.py is located:

/Users/sarikakatti/Documents/streamlit_bill_reader/service_account.json

