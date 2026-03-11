from tkinter import messagebox
import filemanager as fm

class Name_Number_Error(Exception):
    pass

class Empty_Name_Error(Exception):
    pass

class Empty_Doctor_Error(Exception):
    pass

class Empty_Time_Error(Exception):
    pass

class Duplicate_Appointment_Error(Exception):
    pass

class Check_Value():
    def __init__(self, PatientName, DoctorName, Time):
        self.Patientname = PatientName
        self.DoctorName = DoctorName
        self.Time = Time

    def Submit_Button_Fun(self, root):
        try:
            if len(self.Patientname.strip()) == 0:
                raise Empty_Name_Error("Patient name cannot be empty")

            if len(self.DoctorName.strip()) == 0:
                raise Empty_Doctor_Error("Doctor name cannot be empty")

            if len(self.Time.strip()) == 0:
                raise Empty_Time_Error("Time slot cannot be empty")

            if self.check_duplicate_appointment():
                raise Duplicate_Appointment_Error("Appointment already exists for this doctor at this time")

            # If all checks pass, proceed to book appointment
            fm.AppointmentHistoryManager(self.Patientname, self.DoctorName, self.Time).book_appointment()
            messagebox.showinfo("Success", f"Appointment booked with {self.DoctorName} at {self.Time}")
            root.destroy()

        except Name_Number_Error as e:
            messagebox.showerror("Error", str(e))
            root.destroy()

        except Empty_Name_Error as e:
            messagebox.showerror("Error", str(e))
            root.destroy()

        except Empty_Doctor_Error as e:
            messagebox.showerror("Error", str(e))
            root.destroy()

        except Empty_Time_Error as e:
            messagebox.showerror("Error", str(e))
            root.destroy()

        except Duplicate_Appointment_Error as e:
            messagebox.showerror("Error", str(e))
            root.destroy()

    def check_duplicate_appointment(self):
        """Check for duplicate appointments for the same doctor at the same time."""
        return fm.AppointmentHistoryManager.check_duplicate_appointment(self.DoctorName, self.Time)
