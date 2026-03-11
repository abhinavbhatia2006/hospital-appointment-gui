import csv
import os

class AppointmentHistoryManager:
    def __init__(self, PatientName, DoctorName, Time):
        self.Patientname = PatientName
        self.DoctorName = DoctorName
        self.Time = Time
        self.status = "Confirmed"

    def book_appointment(self):
        with open("appointment.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([self.Patientname, self.DoctorName, self.Time, self.status])

    @staticmethod
    def get_appointments_by_doctor(doctor_name):
        appointments = []
        if os.path.exists("appointment.csv"):
            with open("appointment.csv", "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[1] == doctor_name:
                        appointments.append({
                            "Patientname": row[0],
                            "DoctorName": row[1],
                            "Time": row[2],
                            "Status": row[3]
                        })
        return appointments

    @staticmethod
    def complete_appointment(patient_name):
        AppointmentHistoryManager.update_appointment_status(patient_name, "Completed")

    @staticmethod
    def cancel_appointment(patient_name):
        AppointmentHistoryManager.update_appointment_status(patient_name, "Canceled")

    @staticmethod
    def remove_appointment(patient_name):
        appointments = []
        if os.path.exists("appointment.csv"):
            with open("appointment.csv", "r") as f:
                reader = csv.reader(f)
                appointments = [row for row in reader if row[0] != patient_name]

        with open("appointment.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(appointments)

    @staticmethod
    def update_appointment_status(patient_name, new_status):
        appointments = []
        if os.path.exists("appointment.csv"):
            with open("appointment.csv", "r") as f:
                reader = csv.reader(f)
                appointments = [row for row in reader]

        with open("appointment.csv", "w", newline="") as f:
            writer = csv.writer(f)
            for row in appointments:
                if row[0] == patient_name:
                    row[3] = new_status
                writer.writerow(row)

    @staticmethod
    def check_duplicate_appointment(doctor_name, time):
        """Check if an appointment already exists for the given doctor and time."""
        if os.path.exists("appointment.csv"):
            with open("appointment.csv", "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[1] == doctor_name and row[2] == time:
                        return True  # Duplicate found
        return False  # No duplicate found
