#  Modern Scientific Calculator (Python & Tkinter)

Namaste! Ye ek modern aur premium design wala **Scientific Calculator** hai jo Python ke **Tkinter** library se bana hai. Isme aap basic calculations se lekar complex mathematical functions (jaise Trigonometry, Logs, Factorials) sab kuch kar sakte hain.

---

##  Project Overview (English & Hinglish)

Is project ka main goal ek aisa calculator banana tha jo dikhne mein clean ho aur function karne mein powerful. Iska interface Google Calculator se inspired hai aur ye fully responsive hai.

**Main Features:**
- **Scientific Ops:** sin, cos, tan, log, ln, sqrt, etc.
- **Mode Toggle:** Aap Degrees (DEG) aur Radians (RAD) ke beech switch kar sakte hain.
- **Inverse Mode (Inv):** Ek click se sin -> sin⁻¹, log -> 10^x jaisa functions change ho jate hain.
- **Smart Entry:** Isme aap cursor ko kahin bhi le ja kar edit kar sakte hain aur ye auto-multiplication (jaise `5(` ko `5*(`) bhi samajhta hai.

---

## Project Structure (Kaunsi cheez kahan hai?)

Project ko 3 main files mein divide kiya gaya hai taaki code saaf-suthra rahe:

1.  **`calculator.py`**: Ye entry point hai. Jab aap project start karte hain, ye file `ui.py` ko call karke calculator window open karti hai.
2.  **`ui.py`**: Isme saara **User Interface (UI)** ka code hai. Buttons ke colors, fonts, layout aur clicks ko kaise handle karna hai, sab yahan likha hai.
3.  **`functions.py`**: Ye calculator ka **Brain** hai. Isme saari mathematical logic aur calculations likhi gayi hain.

---

##  Logic aur Functions ka Explanation

Har function ke piche ka logic simpaly samjhte hain:

### 1. `functions.py` (The Mathematical Brain)
- **`evaluate()`**: Jab aap `=` dabate hain, ye function pooray expression ko read karta hai. Ye `×` ko `*` mein aur `^` ko `**` mein badal deta hai taaki Python use samajh sake. Iske baad ye `eval()` use karke result nikalta hai.
- **`toggle_mode()`**: Ye bas ek switch hai jo batata hai ki calculation Degree mein karni hai ya Radian mein.
- **`wrap_deg` aur `wrap_inv`**: Python ki `math` library sirf Radians samajhti hai. Isliye ye functions user ke input (Degrees) ko pehle Radian mein convert karte hain aur phir formula apply karte hain.
- **Regex (Regular Expressions)**: Factorial (`!`) aur Percentage (`%`) ko handle karne ke liye humne Regex use kiya hai taaki `5!` ko `math.factorial(5)` mein convert kiya ja sake.

### 2. `ui.py` (The Beautiful Face)
- **`_create_buttons()`**: Ye ek 7-column grid banata hai jisme saare scientific buttons set hote hain.
- **`_handle_click()`**: Jab aap kisi button pe click karte hain, ye check karta hai ki cursor kahan hai aur wahan logic (text) insert karta hai.
- **Inverse Functionality**: `is_inverse` variable check karta hai ki "Inv" button on hai ya nahi. Agar on hai, toh buttons ke labels (text) change ho jate hain (e.g., `sin` becomes `sin⁻¹`).
- **Dynamic Font Size**: Agar display pe text bahut bada ho jaye, toh ye font size ko apne aap chhota kar deta hai taaki screen se bahar na jaye.

### 3. `calculator.py` (The Starter)
- Ye file bas `CalculatorUI` class ka ek object banati hai aur `app.run()` call karti hai. Ye handle karta hai ki agar start hone mein koi error aaye toh wo console pe dikh jaye.

---

## 🛠️ Setup aur Run kaise karein? (Step-by-Step Guide)

Agar aap non-technical hain, toh fikar na karein! Isko setup karna bahut asaan hai. Bas ye steps follow karein:

### Step 1: Python Install Karein (Sabse Jaruri)
Is calculator ko chalane ke liye aapke computer mein **Python** hona chahiye.
1. [python.org](https://www.python.org/downloads/) pe jayein.
2. Sabse upar wala "Download Python" button dabayein.
3. Install karte waqt niche ek option aayega: **"Add Python to PATH"**, usko **Tick (Check)** jarur karein. Ye skip kiya toh program nahi chalega.
4. "Install Now" pe click karein.

### Step 2: Project Folder ko Open karein
1. Jahan bhi aapne ye project save kiya hai, us folder (Scientific-Calculator) ke andar jayein.
2. Folder ke andar aapko `calculator.py`, `ui.py`, aur `functions.py` dikhni chahiye.

### Step 3: Command Prompt (CMD) Open karein
1. Folder ki address bar (upr jahan path likha hota hai) pe click karein.
2. Wahan saara text mita kar bas `cmd` likhein aur **Enter** dabayein.
3. Ek kala (black) box khul jayega jo usi folder se connect hoga.

### Step 4: Calculator Start karein
CMD (us kaale box) mein ye command likhein aur Enter dabayein:
```bash
python calculator.py
```
Bas! Aapka Scientific Calculator screen pe khul jayega.

---

## 🎮 Buttons ka Short Guide

- **Numbers (0-9):** Normal numbers enter karne ke liye.
- **Inv:** Agar aapko inverse functions (jaise sin ki jagah sin⁻¹) chahiye toh isse toggle karein.
- **Deg/Rad:** Isse aap calculation ka angle unit badal sakte hain.
- **C:** Calculator ki screen saaf karne ke liye.
- **⌫ (Backspace):** Ek miltipulation (character) delete karne ke liye.
- **= (Equals):** Final result nikalne ke liye.

---

devloped under the project of PGDCA
