# Personal Finance Tracker

## English

### Project Overview

This is a simple yet effective command-line application designed to help users track their personal expenses. It allows users to add, view, and delete expenses, and provides a visual report of spending by category using pie charts. The data is stored in a SQLite database, making it lightweight and easy to manage.

### Features

*   **Add Expenses**: Record new expenses with details like category, amount, and description.
*   **View All Expenses**: See a comprehensive list of all recorded expenses.
*   **Generate Visual Report**: Get a pie chart visualization of spending distribution across different categories.
*   **Delete Expenses**: Remove specific expenses using their unique ID.
*   **Data Persistence**: All expense data is stored in a local SQLite database.

### Technologies Used

*   Python 3
*   `sqlite3` (built-in Python module for database interaction)
*   `pandas` (for data manipulation and analysis)
*   `matplotlib` (for generating visual reports)

### Installation

1.  **Clone the repository (or download the files):**

    ```bash
    git clone https://github.com/YOUR_USERNAME/personal-finance-tracker.git
    cd personal-finance-tracker
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

### How to Run

Navigate to the project directory and run the `main.py` file:

```bash
python main.py
```

### Usage

Upon running the application, you will be presented with a menu:

```
1. Add Expense
2. View All Expenses
3. Generate Visual Report
4. Delete Expense
5. Exit
Choose an option: 
```

*   **Add Expense**: Enter the category, amount, and a brief description of your expense.
*   **View All Expenses**: Displays a table of all your recorded expenses.
*   **Generate Visual Report**: Creates a `spending_report.png` file in the project directory, showing a pie chart of your spending categories.
*   **Delete Expense**: Prompts you to enter the ID of the expense you wish to remove.
*   **Exit**: Closes the application and saves all changes.

### File Structure

```
personal-finance-tracker/
├── main.py             # Main application logic and user interface
├── database.py         # Handles SQLite database operations
├── analytics.py        # Contains functions for data analysis and report generation
├── requirements.txt    # Lists Python dependencies
└── README.md           # Project documentation (this file)
```

## فارسی

### معرفی پروژه

این یک برنامه خط فرمان ساده و در عین حال کارآمد است که برای کمک به کاربران در ردیابی هزینه‌های شخصی خود طراحی شده است. این برنامه به کاربران امکان می‌دهد هزینه‌ها را اضافه، مشاهده و حذف کنند و یک گزارش تصویری از هزینه‌ها بر اساس دسته‌بندی با استفاده از نمودارهای دایره‌ای ارائه می‌دهد. داده‌ها در یک پایگاه داده SQLite ذخیره می‌شوند که آن را سبک و مدیریت آن را آسان می‌کند.

### ویژگی‌ها

*   **افزودن هزینه**: ثبت هزینه‌های جدید با جزئیاتی مانند دسته‌بندی، مبلغ و توضیحات.
*   **مشاهده همه هزینه‌ها**: مشاهده لیستی جامع از تمام هزینه‌های ثبت شده.
*   **تولید گزارش تصویری**: دریافت یک نمودار دایره‌ای از توزیع هزینه‌ها در دسته‌بندی‌های مختلف.
*   **حذف هزینه‌ها**: حذف هزینه‌های خاص با استفاده از شناسه منحصر به فرد آنها.
*   **ماندگاری داده‌ها**: تمام داده‌های هزینه در یک پایگاه داده محلی SQLite ذخیره می‌شوند.

### فناوری‌های استفاده شده

*   پایتون 3
*   `sqlite3` (ماژول داخلی پایتون برای تعامل با پایگاه داده)
*   `pandas` (برای دستکاری و تحلیل داده‌ها)
*   `matplotlib` (برای تولید گزارش‌های تصویری)

### نصب

1.  **کلون کردن مخزن (یا دانلود فایل‌ها):**

    ```bash
    git clone https://github.com/YOUR_USERNAME/personal-finance-tracker.git
    cd personal-finance-tracker
    ```

2.  **نصب وابستگی‌ها:**

    ```bash
    pip install -r requirements.txt
    ```

### نحوه اجرا

به دایرکتوری پروژه بروید و فایل `main.py` را اجرا کنید:

```bash
python main.py
```

### راهنمای استفاده

پس از اجرای برنامه، یک منو به شما نمایش داده می‌شود:

```
1. Add Expense
2. View All Expenses
3. Generate Visual Report
4. Delete Expense
5. Exit
Choose an option: 
```

*   **افزودن هزینه**: دسته‌بندی، مبلغ و توضیحات مختصری از هزینه خود را وارد کنید.
*   **مشاهده همه هزینه‌ها**: جدولی از تمام هزینه‌های ثبت شده شما را نمایش می‌دهد.
*   **تولید گزارش تصویری**: یک فایل `spending_report.png` در دایرکتوری پروژه ایجاد می‌کند که نمودار دایره‌ای از دسته‌بندی‌های هزینه‌های شما را نشان می‌دهد.
*   **حذف هزینه**: از شما می‌خواهد شناسه هزینه‌ای را که می‌خواهید حذف کنید وارد کنید.
*   **خروج**: برنامه را می‌بندد و تمام تغییرات را ذخیره می‌کند.

### ساختار فایل

```
personal-finance-tracker/
├── main.py             # منطق اصلی برنامه و رابط کاربری
├── database.py         # عملیات پایگاه داده SQLite را مدیریت می‌کند
├── analytics.py        # شامل توابع تحلیل داده و تولید گزارش است
├── requirements.txt    # لیست وابستگی‌های پایتون
└── README.md           # مستندات پروژه (این فایل)
```
