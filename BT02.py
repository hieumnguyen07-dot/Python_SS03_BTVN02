print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Reason(s) for rejection:")
    
    if donor_age < 18:
        print("- Age must be 18 or older (Current: {} years old).".format(donor_age))
    if donor_weight < 50:
        print("- Weight must be 50 kg or heavier (Current: {} kg).".format(donor_weight))