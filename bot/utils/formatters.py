from bot.config import COMPANY_NAME


def format_application_summary(data: dict) -> str:
    """Format application data into a readable summary for HR group"""
    summary = f"""
╔═══════════════════════════════════════╗
║   YANGI ISH ARIZASI - {COMPANY_NAME.upper()}   ║
╚═══════════════════════════════════════╝

📍 SHAHAR: {data.get('city', 'N/A')}
🏢 FILIAL: {data.get('branch', 'N/A')}
📋 BO'LIM: {data.get('department', 'N/A')}
💼 LAVOZIM: {data.get('position', 'N/A')}

👤 SHAXSIY MA'LUMOTLAR:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Pasportdagi ism: {data.get('passport_name', 'N/A')}
• Pasportdagi familiya: {data.get('passport_surname', 'N/A')}
• Otasining ismi: {data.get('father_name', 'N/A')}
• Tug'ilgan sana: {data.get('date_of_birth', 'N/A')}
• To'liq manzil: {data.get('address', 'N/A')}
• Telefon: {data.get('phone', 'N/A')}
• Talaba: {data.get('is_student', 'N/A')}
• Ma'lumoti: {data.get('education', 'N/A')}
• Jins: {data.get('gender', 'N/A')}

🗣️ TIL BILIMI:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Rus tili darajasi: {data.get('russian_level', 'N/A')}
• Rus tili audio: {'Yuklangan' if data.get('russian_voice') else "Yo'q (Past daraja)"}
• Ingliz tili darajasi: {data.get('english_level', 'N/A')}
• Ingliz tili media: {'Yuklangan' if data.get('english_media') else "Yo'q (Past daraja)"}
• IELTS sertifikati: {'Yuklangan' if data.get('ielts_certificate') else "Yo'q"}

💼 ISH TAJRIBASI:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Tajriba: {data.get('work_experience', 'N/A')}
• Oxirgi ish joyi va ketish sababi: {data.get('last_workplace', 'N/A')}

📸 QO'SHIMCHA:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Qayerdan eshitdingiz: {data.get('hear_about', 'N/A')}
• Rasm: {'Yuklangan' if data.get('photo') else "Yuklanmagan"}
• CV: {'Yuklangan' if data.get('cv') else "Yuklanmagan"}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 ARIZA SANASI: {data.get('submission_date', 'N/A')}
👤 ARIZA BERUVCHI: @{data.get('username', 'N/A')}
🆔 USER ID: {data.get('user_id', 'N/A')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    return summary
