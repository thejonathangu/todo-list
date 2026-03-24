# Todo List App Instructions

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Migrate Database**:
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

3.  **Run Server**:
    ```bash
    python manage.py runserver
    ```

## Usage

*   There are two main views:
    1.  **All Tasks**: Shows every task you've created.
    2.  **Tasks Due Today**: A filtered view for your daily morning planning.
*   **Morning Reminder**:
    *   To simulate the morning reminder email/notification, run:
        ```bash
        python manage.py send_morning_reminders
        ```
    *   This command checks for tasks due *today* and prints them to the console.

## Testing

Run the included tests to verify functionality:
```bash
python manage.py test
```
