import csv


def write_file(users, output):
    with open(output, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["username", "email", "attributes", "createdAt",
                        "updatedAt", "isEnable", "status", "MFAOptions"])

        for user in users:
            writer.writerow([
                user["username"],
                user["email"],
                user["attrs"],
                user["createdAt"],
                user["updatedAt"],
                user["enable"],
                user["status"],
                user["mfaOptions"],
            ])
