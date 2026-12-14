
from datetime import datetime

# Store all appointments
appointments = {}

# Starting appointment ID
next_appointment_number = 101

# Clinic timings
CLINIC_START = "09:00"
CLINIC_END = "16:30"


def generate_appointment_id():
    """Generate a new appointment ID."""
    global next_appointment_number

    appointment_id = f"A{next_appointment_number}"
    next_appointment_number += 1

    return appointment_id


def validate_date(date):
    """Validate appointment date."""
    try:
        appointment_date = datetime.strptime(date, "%d-%m-%Y")

        if appointment_date.date() < datetime.now().date():
            print("Error: Appointment date cannot be in the past.")
            return False

        return True

    except ValueError:
        print("Error: Invalid date format. Use DD-MM-YYYY.")
        return False


def validate_time(time):
    """Validate appointment time."""
    try:
        appointment_time = datetime.strptime(time, "%H:%M").time()
        start_time = datetime.strptime(CLINIC_START, "%H:%M").time()
        end_time = datetime.strptime(CLINIC_END, "%H:%M").time()

        if appointment_time < start_time or appointment_time > end_time:
            print(f"Error: Clinic timing is {CLINIC_START} to {CLINIC_END}.")
            return False

        if appointment_time.minute not in [0, 30]:
            print("Error: Use 30-minute intervals.")
            print("Example: 09:00, 09:30, 10:00")
            return False

        return True

    except ValueError:
        print("Error: Invalid time format. Use HH:MM.")
        return False


def doctor_slot_available(doctor_name, date, time, exclude_id=None):
    """Check doctor availability."""

    for appointment_id, appointment in appointments.items():

        if appointment_id == exclude_id:
            continue

        if (
            appointment["doctor_name"].lower() == doctor_name.lower()
            and appointment["date"] == date
            and appointment["time"] == time
        ):
            return False

    return True


def book_appointment():
    """Book a new appointment."""

    print("\n========== BOOK APPOINTMENT ==========")

    patient_name = input("Enter patient name: ").strip()
    if not patient_name:
        print("Patient name cannot be empty.")
        return

    doctor_name = input("Enter doctor name: ").strip()
    if not doctor_name:
        print("Doctor name cannot be empty.")
        return

    while True:
        date = input("Enter date (DD-MM-YYYY): ").strip()
        if validate_date(date):
            break

    while True:
        time = input("Enter time (HH:MM): ").strip()
        if validate_time(time):
            break

    if not doctor_slot_available(doctor_name, date, time):
        print("Sorry! Doctor already has an appointment at this time.")
        return

    appointment_id = generate_appointment_id()

    appointments[appointment_id] = {
        "patient_name": patient_name,
        "doctor_name": doctor_name,
        "date": date,
        "time": time
    }

    print("\nAppointment booked successfully!")
    print("Appointment ID:", appointment_id)
    print("Patient Name:", patient_name)
    print("Doctor Name:", doctor_name)
    print("Date:", date)
    print("Time:", time)


def view_appointments():
    """Display all appointments."""

    print("\n========== ALL APPOINTMENTS ==========")

    if not appointments:
        print("No appointments found.")
        return

    for appointment_id, appointment in appointments.items():
        print("\nAppointment ID:", appointment_id)
        print("Patient Name:", appointment["patient_name"])
        print("Doctor Name:", appointment["doctor_name"])
        print("Date:", appointment["date"])
        print("Time:", appointment["time"])


def reschedule_appointment():
    """Reschedule an existing appointment."""

    print("\n========== RESCHEDULE APPOINTMENT ==========")

    if not appointments:
        print("No appointments available.")
        return

    appointment_id = input("Enter appointment ID: ").strip().upper()

    if appointment_id not in appointments:
        print("Appointment ID not found.")
        return

    appointment = appointments[appointment_id]

    print("Current Date:", appointment["date"])
    print("Current Time:", appointment["time"])

    while True:
        new_date = input("Enter new date (DD-MM-YYYY): ").strip()
        if validate_date(new_date):
            break

    while True:
        new_time = input("Enter new time (HH:MM): ").strip()
        if validate_time(new_time):
            break

    doctor_name = appointment["doctor_name"]

    if not doctor_slot_available(
        doctor_name, new_date, new_time, appointment_id
    ):
        print("Doctor is not available at this time.")
        return

    appointment["date"] = new_date
    appointment["time"] = new_time

    print("Appointment rescheduled successfully!")


def cancel_appointment():
    """Cancel an existing appointment."""

    print("\n========== CANCEL APPOINTMENT ==========")

    appointment_id = input("Enter appointment ID: ").strip().upper()

    if appointment_id in appointments:
        del appointments[appointment_id]
        print("Appointment cancelled successfully!")
    else:
        print("Appointment ID not found.")


def search_appointment():
    """Search appointment using appointment ID."""

    print("\n========== SEARCH APPOINTMENT ==========")

    appointment_id = input("Enter appointment ID: ").strip().upper()

    if appointment_id in appointments:
        appointment = appointments[appointment_id]

        print("\nAppointment Found!")
        print("Appointment ID:", appointment_id)
        print("Patient Name:", appointment["patient_name"])
        print("Doctor Name:", appointment["doctor_name"])
        print("Date:", appointment["date"])
        print("Time:", appointment["time"])

    else:
        print("Appointment not found.")


def main():
    """Main menu of the appointment scheduler."""

    while True:
        print("\n======================================")
        print("     HOSPITAL APPOINTMENT SCHEDULER")
        print("======================================")
        print("1. Book Appointment")
        print("2. View All Appointments")
        print("3. Reschedule Appointment")
        print("4. Cancel Appointment")
        print("5. Search Appointment")
        print("6. Exit")
        print("======================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            book_appointment()

        elif choice == "2":
            view_appointments()

        elif choice == "3":
            reschedule_appointment()

        elif choice == "4":
            cancel_appointment()

        elif choice == "5":
            search_appointment()

        elif choice == "6":
            print("Thank you for using Hospital Appointment Scheduler!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


# Run the program
if __name__ == "__main__":
    main()
