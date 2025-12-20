def print_line_by_line(result: dict):
    status = result.get("status")
    print("STATUS:", status)

    # 🟡 Incomplete request (missing info)
    if status == "INCOMPLETE":
        print("MISSING INFORMATION:")
        for field in result.get("missing_fields", []):
            print("-", field)
        return

    # ❌ Refused or failed requests
    if status in ("REFUSED", "FAILED"):
        print("REASON:", result.get("reason"))
        return

    # ✅ Successful scheduling
    if status == "SUCCESS":
        appointment = result.get("appointment", {})
        insurance = result.get("insurance", {})

        print("\nAPPOINTMENT DETAILS")
        print("-------------------")
        print("Appointment ID :", appointment.get("appointment_id"))
        print("Patient ID     :", appointment.get("patient_id"))
        print("Specialty      :", appointment.get("specialty"))
        print("Slot           :", appointment.get("slot"))
        print("Status         :", appointment.get("status"))

        if insurance:
            print("\nINSURANCE DETAILS")
            print("-----------------")
            print("Patient ID :", insurance.get("patient_id"))
            print("Specialty  :", insurance.get("specialty"))
            print("Eligible   :", insurance.get("eligible"))

        return

    # 🔒 Absolute fallback (should not happen)
    print("REASON: Unknown response")
