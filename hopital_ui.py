import tkinter as tk
from tkinter import messagebox, ttk
import logic
import filemanager

class HospitalUI():
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600")
        self.root.config(bg='light cyan')
        self.root.title('Hospital Management System')

        # Title
        tk.Label(self.root, text='SKANDA HOSPITAL', bg='SeaGreen1', font='comicsansms 20 bold').place(relx=0.5, rely=0.05, anchor=tk.CENTER)

        # Buttons
        tk.Button(self.root, text='Book Appointment', bg='thistle3', font='comicsansms 12 bold', command=self.BookAppWin).place(relx=0.5, rely=0.4, anchor=tk.CENTER)
        tk.Button(self.root, text='Manage Appointments', bg='thistle3', font='comicsansms 12 bold', command=self.ManageAppWin).place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.patient_name = tk.StringVar()

    def BookAppWin(self):
        self.BookApp_Win = tk.Toplevel(self.root)
        self.BookApp_Win.config(bg='LemonChiffon3')
        self.BookApp_Win.geometry("800x600")
        self.BookApp_Win.grab_set()

        # Labels and Inputs for Booking Appointment
        tk.Label(self.BookApp_Win, text="Patient Name", font='comicsansms 12 bold').place(relx=0.4, rely=0.3, anchor=tk.CENTER)
        self.Patient_Name_Entry = tk.Entry(self.BookApp_Win, textvariable=self.patient_name)
        self.Patient_Name_Entry.place(relx=0.6, rely=0.3, anchor=tk.CENTER)

        tk.Label(self.BookApp_Win, text='Doctor', font='comicsansms 12 bold').place(relx=0.4, rely=0.4, anchor=tk.CENTER)
        Doctor_list = ['Dr. Abhinav', 'Dr. Haneesh', 'Dr. Rishi']
        self.g = ttk.Combobox(self.BookApp_Win, values=Doctor_list, state='readonly')  # Make it read-only
        self.g.place(relx=0.6, rely=0.4, anchor=tk.CENTER)

        tk.Label(self.BookApp_Win, text='Time Slot', font='comicsansms 12 bold').place(relx=0.4, rely=0.5, anchor=tk.CENTER)
        Time_Slot = ['10:00 AM', '12:00 PM', '03:00 PM']
        self.h = ttk.Combobox(self.BookApp_Win, values=Time_Slot, state='readonly')  # Make it read-only
        self.h.place(relx=0.6, rely=0.5, anchor=tk.CENTER)

        # Submit Button
        tk.Button(self.BookApp_Win, text="Submit", padx=10, pady=10, font='calibri 12 bold', command=self.submit_appointment).place(relx=0.5, rely=0.7)

    def submit_appointment(self):
        patient_name = self.Patient_Name_Entry.get()
        selected_doctor = self.g.get()
        selected_time = self.h.get()

        # Error handling and validation logic before booking
        try:
            logic.Check_Value(patient_name, selected_doctor, selected_time).Submit_Button_Fun(self.BookApp_Win)
        except logic.Empty_Name_Error:
            messagebox.showerror("Error", "Patient name cannot be empty.")
        except logic.Empty_Doctor_Error:
            messagebox.showerror("Error", "Doctor name cannot be empty.")
        except logic.Empty_Time_Error:
            messagebox.showerror("Error", "Time slot cannot be empty.")
        except logic.Duplicate_Appointment_Error as e:
            messagebox.showerror("Error", str(e))

    def ManageAppWin(self):
        self.ManageApp_Win = tk.Toplevel(self.root)
        self.ManageApp_Win.config(bg='LemonChiffon3')
        self.ManageApp_Win.geometry("800x600")
        self.ManageApp_Win.grab_set()

        # Title
        tk.Label(self.ManageApp_Win, text="Manage Appointments", font='comicsansms 15 bold').place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Doctor Selection
        tk.Label(self.ManageApp_Win, text="Select Doctor", font='comicsansms 12 bold').place(relx=0.4, rely=0.2, anchor=tk.CENTER)
        Doctor_list = ['Dr. Abhinav', 'Dr. Haneesh', 'Dr. Rishi']
        self.selected_doctor = ttk.Combobox(self.ManageApp_Win, values=Doctor_list, state='readonly')
        self.selected_doctor.place(relx=0.6, rely=0.2, anchor=tk.CENTER)

        # tk.Button(self.ManageApp_Win, text="View Appointments", padx=10, pady=10, font='calibri 12 bold', command=self.load_appointments).place(relx=0.5, rely=0.8, anchor=tk.CENTER)

        # Text box to display appointments
        self.appointment_display = tk.Listbox(self.ManageApp_Win, width=80, height=20, selectmode=tk.SINGLE)
        self.appointment_display.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Action buttons (Complete, Cancel, Remove)
        self.complete_button = tk.Button(self.ManageApp_Win, text="Complete Appointment", command=self.complete_appointment, state='disabled')
        self.complete_button.place(relx=0.4, rely=0.85, anchor=tk.CENTER)

        self.cancel_button = tk.Button(self.ManageApp_Win, text="Cancel Appointment", command=self.cancel_appointment, state='disabled')
        self.cancel_button.place(relx=0.5, rely=0.85, anchor=tk.CENTER)

        self.remove_button = tk.Button(self.ManageApp_Win, text="Remove Appointment", command=self.remove_appointment, state='disabled')
        self.remove_button.place(relx=0.6, rely=0.85, anchor=tk.CENTER)
        self.selected_doctor.bind('<<ComboboxSelected>>',self.load_appointments)

    def load_appointments(self, event):
        doctor = self.selected_doctor.get()
        if doctor:
            appointments = filemanager.AppointmentHistoryManager.get_appointments_by_doctor(doctor)
            self.appointment_display.delete(0, tk.END)  # Clear previous entries

            for appointment in appointments:
                # Add each appointment as a selectable list item
                display_text = f"Patient: {appointment['Patientname']}, Time: {appointment['Time']}, Status: {appointment['Status']}"
                self.appointment_display.insert(tk.END, display_text)

            # Enable buttons when appointments are loaded
            self.complete_button.config(state='normal')
            self.cancel_button.config(state='normal')
            self.remove_button.config(state='normal')
        else:
            messagebox.showwarning("Warning", "Please select a doctor.")

    def complete_appointment(self):
        selected = self.appointment_display.curselection()
        if selected:
            selected_text = self.appointment_display.get(selected)
            patient_name = selected_text.split(",")[0].split(":")[1].strip()

            filemanager.AppointmentHistoryManager.complete_appointment(patient_name)
            messagebox.showinfo("Success", f"Appointment for {patient_name} marked as completed!")
            self.load_appointments()  # Reload the appointments list

    def cancel_appointment(self):
        selected = self.appointment_display.curselection()
        if selected:
            selected_text = self.appointment_display.get(selected)
            patient_name = selected_text.split(",")[0].split(":")[1].strip()

            filemanager.AppointmentHistoryManager.cancel_appointment(patient_name)
            messagebox.showinfo("Success", f"Appointment for {patient_name} marked as canceled!")
            self.load_appointments()  # Reload the appointments list

    def remove_appointment(self):
        selected = self.appointment_display.curselection()
        if selected:
            selected_text = self.appointment_display.get(selected)
            patient_name = selected_text.split(",")[0].split(":")[1].strip()
            self.appointment_display.delete(selected[0])
            filemanager.AppointmentHistoryManager.remove_appointment(patient_name)
            messagebox.showinfo("Success", f"Appointment for {patient_name} removed!")
        
        self.selected_doctor.set(self.selected_doctor.get())  # Reload the appointments list


if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalUI(root)
    root.mainloop()
