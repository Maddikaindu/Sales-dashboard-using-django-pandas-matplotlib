📊 Sales Dashboard using Django and Pandas

### 📘 Overview

The Sales Dashboard is a Django web application integrated with Pandas for sales data analysis.
Users can upload a CSV file containing sales records, and the system automatically analyzes the data to generate interactive visual insights like total/average sales, top products, and monthly trends — all visualized using Matplotlib charts embedded in the dashboard.


---

### ⚙ Features

CSV file upload using Django FileField

Data processing with Pandas

Visualization with Matplotlib

In-memory chart rendering using BytesIO and Base64

Displays insights such as:

✅ Total and average sales

✅ Unique customers

✅ Monthly sales trend

✅ Top 5 best-selling products (bar chart)

✅ Margin vs turnover (scatter plot)


Dynamic media file handling with Django’s MEDIA settings



---

### 🧩 Tech Stack

Backend: Django (Python)

Data Analysis: Pandas

Visualization: Matplotlib

Storage: Django FileField (CSV upload)

Encoding: Base64 for chart embedding

Frontend: HTML



---

### 🗂 Project Structure

Apps:

salesapp – handles file upload, data analysis, and dashboard rendering


Model:

class SalesFile(models.Model):
    file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

Key Folders:

media/ → stores uploaded CSV files

templates/ → contains HTML dashboards

static/ → (optional) for CSS/JS files



---

### ⚙ How It Works

1. User uploads a sales CSV file through the web interface.


2. The file is temporarily saved in the media/uploads/ folder.


3. Django reads it using Pandas:

df = pd.read_csv(uploaded_file.path)


4. The app calculates:

Total sales

Average sales

Unique customers (df['Customer_ID'].nunique())

Monthly trend (df.groupby('Month')['Sales'].sum())



5. Generates:

Bar chart for Top 5 Products

Line chart for Monthly Trend

Scatter chart for Margin vs Turnover



6. Charts are created in memory using BytesIO, encoded with base64, and sent to the template:

buf = BytesIO()
plt.savefig(buf, format='png')
buf.seek(0)
img_base64 = base64.b64encode(buf.read()).decode('utf-8')


7. Finally, the dashboard displays charts directly in the HTML using:

<img src="data:image/png;base64,{{ img_base64 }}" />




---

### 🧱 Media Settings

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

These settings allow Django to handle uploaded files.
The uploaded sales file is stored temporarily inside the media folder before processing.


---

### 🚀 Installation (Local Setup)

1. Clone the repository:

git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>


2. Create a virtual environment:

python -m venv venv
venv\Scripts\activate     # for Windows
source venv/bin/activate  # for Mac/Linux


3. Install dependencies:

pip install django pandas matplotlib


4. Run the server:

python manage.py runserver


5. Upload a CSV file through the interface and view the sales insights dashboard.




---

### 🧠 Key Learning

This project helped me understand:

Integrating Pandas with Django for backend data analysis

Handling file uploads using FileField and MEDIA settings

Generating and displaying Matplotlib charts dynamically

Using BytesIO and Base64 for in-memory image rendering

Passing key-value pairs (chart data) from views to templates
