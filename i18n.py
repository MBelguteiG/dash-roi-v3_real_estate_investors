"""Page text in English and Mongolian. Each entry: key: (English, Монгол)."""

LANG_NAMES = {"en": "English", "mn": "Монгол"}

TEXT = {
    # --- top bar ---
    "strategy": ("Investment strategy", "Хөрөнгө оруулалтын стратеги"),
    "scenario": ("Scenario", "Хувилбар"),
    "model_Rental": ("Rental", "Түрээсийн байр"),
    "model_BRRR": ("BRRR", "АЗТД"),
    "model_Flip": ("Flip", "Засаад зарах"),
    "sc_Conservative": ("Conservative", "Гутранги"),
    "sc_Base": ("Base", "Суурь"),
    "sc_Aggressive": ("Aggressive", "Өөдрөг"),

    # --- quick start ---
    "quick_start": ("Quick start", "Ашиглалтын заавар"),
    "quick_body": (
        "1. **Pick a model and scenario** in the top bar: Rental, BRRR or Flip; "
        "Conservative, Base or Aggressive.\n"
        "2. **Enter the deal.** Press Enter after typing a number, or use − and +.\n"
        "3. **Read the verdict.** The tiles give the headline numbers; "
        "Investor view explains the verdict and what would fix it. "
        "Lender view shows how a lender sizes the loan and whether it is likely to fund.\n"
        "4. **Most you should pay** is the most you can pay and still meet your target "
        "(for Flip, the max allowable offer).",
        "1. **Хөрөнгө оруулалтын стратеги болон хувилбараа сонгоно уу** (дээд мөрөнд): "
        "Түрээсийн байр, АЗТД (Авах → Засах → Түрээслүүлэх → Дахин санхүүжүүлэх) "
        "эсвэл Засаад зарах, Гутранги, Суурь эсвэл Өөдрөг.\n"
        "2. **Үл хөдлөх эд хөрөнгийн мэдээллээ оруулна уу.** Мэдээлэлээ бичсэний дараа Enter дарах, "
        "эсвэл − болон + товч ашиглана.\n"
        "3. **Шийдвэрийг уншина уу.** Танд санхүүгийн үзүүлэлтүүдийг харуулна. "
        "Хөрөнгө оруулагчийн хувьд шийдвэрийн шалтгаан болон мөн ямар хүчин зүйлийг өөрчилбөл "
        "та хөрөнгө оруулалтын зорилгодоо хүрэхийг тайлбарлана. Зээлдүүлэгчийн хувьд банк зээлийг хэрхэн тооцож, "
        "зээл олгох магадлалыг харуулна.\n"
        "4. **Төлж болох дээд үнэ** нь таны хүсэж байгаа хөрөнгө оруулалтын өгөөжийн зорилтыг хангах дээд үнэ "
        "(Засаад зарах үед: засвар, зээл, эзэмших болон борлуулалтын зардлын дараа ашгийн зорилтдоо хүрэхийн тулд худалдагчид санал болгох хамгийн өндөр үнэ).",
    ),

    # --- share a deal by link (Dec 18, 2026) ---
    "share_btn": ("Share", "Хуваалцах"),
    "share_how": ("Copy this link to save the deal or send it to a partner or lender. "
                  "It opens this page with the same numbers.",
                  "Энэ холбоосыг хуулж аваад тооцоогоо хадгалах эсвэл хамтрагч, "
                  "зээлдүүлэгчдээ илгээж болно. Холбоосыг нээхэд яг ижил тоонуудтай "
                  "энэ хуудас нээгдэнэ."),
    "share_note": ("Anyone with the link can see these numbers. Your income and monthly "
                   "debts (Fannie Mae / Freddie Mac view) are never put in the link.",
                   "Холбоостой хүн бүр эдгээр тоог харах боломжтой. Таны орлого болон "
                   "сарын өрийн төлбөр (Fannie Mae / Freddie Mac хэсэг) холбоост "
                   "хэзээ ч орохгүй."),
    "share_clear": ("Clear all boxes", "Бүх нүдийг цэвэрлэх"),

    # --- dropdown options ---
    "st_Illinois": ("Illinois", "Иллинойс"),
    "st_California": ("California", "Калифорни"),
    "pt_SFH": ("SFH", "Хаус"),
    "pt_Condo": ("Condo", "Кондо (орон сууц)"),
    "pt_Townhouse": ("Townhouse", "Таунхаус"),
    "pt_Duplex": ("Duplex", "Хоёр айлын байшин"),
    "rt_Cash-Out": ("Cash-Out", "Бэлэн мөнгө гаргаж авах"),
    "rt_Rate/Term": ("Rate/Term", "Зөвхөн зээлийн нөхцөл солих"),

    # --- input labels ---
    "state": ("State", "Муж"),
    "type": ("Type", "Төрөл"),
    "price": ("Price", "Үнэ"),
    "down": ("Down payment %", "Урьдчилгаа төлбөр %"),
    "rate": ("Loan rate %", "Зээлийн хүү %"),
    "rent": ("Rent / mo", "Түрээс / сар"),
    "years": ("Years you'll own it", "Эзэмших хугацаа (жил)"),
    "goal": ("Return goal %", "Өгөөжийн зорилт %"),
    "rehab": ("Repair budget", "Засварын төсөв"),
    "arv": ("Value after repairs", "Засварын дараах үнэ цэнэ"),
    "arv_flip": ("Sale price after repairs", "Засварын дараах зарах үнэ"),
    "hm_ltv": ("Short-term loan %", "Богино хугацааны зээл %"),
    "hm_rate": ("Short-term rate %", "Богино хугацааны зээлийн хүү %"),
    "refi_month": ("Months to refinance", "Дахин санхүүжүүлэх сар"),
    "repair_months": ("Repair months", "Засварын хугацаа, сар"),
    "refi_ltv": ("New loan % of value", "Зээл, байрны үнэлгээний харьцаа %"),
    "post_rate": ("New loan rate %", "Шинэ зээлийн хүү %"),
    "refi_type": ("Refinance type", "Дахин санхүүжилтийн төрөл"),
    "hold": ("Months to fix and sell", "Засах болон зарах хугацаа (сар)"),
    "profit_goal": ("Profit goal %", "Ашгийн зорилт %"),
    "lender_fee": ("Lender fee %", "Зээлдүүлэгчийн шимтгэл %"),
    "utilities": ("Utilities / mo", "Ашиглалтын зардал / сар"),
    "upkeep": ("Upkeep & security / mo", "Арчилгаа, хамгаалалт / сар"),
    "hoa": ("HOA / mo", "СӨХ төлбөр / сар"),
    "hoa_default": ("default {x}", "үндсэн {x}"),
    "start_title": ("Enter your deal to see the numbers",
                    "Тооцоог харахын тулд мэдээллээ оруулна уу"),
    "start_note": ("Every box starts empty: nothing is filled in for you. Type 0 where a "
                   "cost doesn't apply. HOA, property tax and insurance can stay empty to "
                   "use the state average.",
                   "Бүх талбар хоосон эхэлнэ. Хамаарахгүй зардлын талбарт 0 гэж бичнэ үү. "
                   "СӨХ төлбөр, татвар, даатгалын талбарыг хоосон орхивол муж улсын "
                   "дундажийг ашиглана."),
    "start_missing": ("Still empty: {x}", "Хоосон байгаа талбар: {x}"),
    "dscr_min": ("Minimum DSCR", "Түрээс / сарын төлбөрийн доод харьцаа"),
    "tax_yr": ("Property tax / yr", "Үл хөдлөх эд хөрөнгийн албан татвар / жил"),
    "ins_yr": ("Insurance / yr", "Даатгал / жил"),
    "points": ("Points to lower rate", "Хүү бууруулах оноо (points)"),
    "fees": ("Lender fees", "Зээлийн шимтгэл, хураамж"),

    # --- input help notes (the ? icons) ---
    "h_price": ("What you pay for the property.",
                "Үл хөдлөх хөрөнгөнд төлөх үнэ."),
    "h_price_before": ("What you pay for the property before repairs.",
                       "Засварлахаас өмнө худалдаж авах үнэ."),
    "h_down": ("Cash you put down, as a % of the price. The rest is the loan.",
               "Үнийн хэдэн хувийг бэлнээр төлөх вэ. Үлдсэнийг зээлээр санхүүжүүлнэ."),
    "h_rate": ("Yearly interest rate on the loan, before any points.",
               "Зээлийн жилийн хүү (оноо худалдаж авахаас өмнөх)."),
    "h_rent": ("Monthly rent you expect to collect.",
               "Сар бүр түрээслэхээр тооцож буй түрээсийн төлбөр."),
    "h_rent_brrr": ("Monthly rent once it's fixed up and rented.",
                    "Засвар дуусч түрээслэсний дараах сарын түрээс."),
    "h_years": ("When you plan to sell.", "Хэдэн жилийн дараа зарахаар төлөвлөж байна."),
    "h_goal": ("The yearly return you want on the cash you put in.",
               "Оруулсан хөрөнгө оруулалтаасаа хүсч буй жилийн өгөөж."),
    "h_rehab": ("What you expect to spend fixing it up.",
                "Засварт зарцуулахаар тооцож буй мөнгө."),
    "h_arv": ("What it should be worth once fixed up (ARV).",
              "Засвар дууссаны дараах зах зээлийн үнэ цэнэ."),
    "h_arv_flip": ("What you expect to sell it for once fixed up (ARV).",
                   "Засвар дууссаны дараа зарна гэж тооцож буй үнэ."),
    "h_hm_ltv": ("The short-term (hard money) loan as a % of the price. Usually 70–90%. "
                 "Ask your lender.",
                 "Богино хугацааны (hard money) зээл, үнийн хувиар. Ихэвчлэн 70–90%. "
                 "Зээлдүүлэгчээсээ лавлана уу."),
    "h_hm_rate": ("Yearly interest on the short-term loan. You pay interest only. "
                  "Usually 10–14%. Ask your lender.",
                  "Богино хугацааны зээлийн жилийн хүү. Зөвхөн хүүг нь төлнө. "
                  "Ихэвчлэн 10–14%. Зээлдүүлэгчээсээ лавлана уу."),
    "h_refi_month": ("**What it is:** How many months after you buy you swap the short-term loan "
                     "for a regular 30-year loan. It must be before the month you sell.\n\n"
                     "**When it's allowed:**\n\n"
                     "- Cash-Out: with a Fannie Mae or Freddie Mac loan, from month 12 "
                     "(Fannie Mae Selling Guide B2-1.3-03).\n"
                     "- Rate/Term: no waiting period.\n"
                     "- DSCR loan: each lender has its own rules. Ask your lender.",
                     "**Энэ юу вэ:** Байраа худалдаж авснаас хойш хэд дэх сард богино хугацааны "
                     "зээлээ ердийн 30 жилийн зээлээр солих боломжтой вэ. Байраа зарах сараас "
                     "өмнө байх ёстой.\n\n"
                     "**Хэзээ боломжтой вэ:**\n\n"
                     "- Бэлэн мөнгө гаргаж авах: Fannie Mae, Freddie Mac-ийн зээлээр 12 дахь "
                     "сараас эхлэн (Fannie Mae Selling Guide B2-1.3-03).\n"
                     "- Зөвхөн зээлийн нөхцөл солих: хүлээх хугацаа байхгүй.\n"
                     "- DSCR зээл: зээлдүүлэгч бүрийн журам өөр. Зээлдүүлэгчээсээ лавлана уу."),
    "h_repair_months": ("**What it is:** How many months the repairs take, counted from the "
                        "purchase. The property is empty then: no rent, but you pay property tax, "
                        "insurance, HOA and the short-term loan interest.\n\n"
                        "**After the repairs:** a tenant moves in and rent starts, even if the "
                        "refinance is later. You keep paying the short-term loan interest until "
                        "the refinance.\n\n"
                        "- It can't be more than months to refinance.\n"
                        "- If it equals months to refinance, rent starts after the refinance.",
                        "**Энэ юу вэ:** Байраа худалдаж авснаас хойш засвар хэдэн сар үргэлжлэх "
                        "вэ. Энэ хугацаанд байр хоосон байна: түрээсийн орлого байхгүй ч үл "
                        "хөдлөх хөрөнгийн албан татвар, даатгал, СӨХ төлбөр, богино хугацааны "
                        "зээлийн хүүг төлнө.\n\n"
                        "**Засварын дараа:** түрээслэгч орж, түрээсийн орлого эхэлнэ. Дахин "
                        "санхүүжилт хүртэл богино хугацааны зээлийн хүүг үргэлжлүүлэн төлнө.\n\n"
                        "- Дахин санхүүжүүлэх сараас их байж болохгүй.\n"
                        "- Дахин санхүүжүүлэх сартай тэнцүү бол түрээсийн орлого дахин "
                        "санхүүжилтийн дараа эхэлнэ."),
    "h_refi_ltv": ("The new 30-year loan as a % of the value after repairs. Usually 70–75% "
                   "for a cash-out refinance. Ask your lender.",
                   "Шинэ 30 жилийн зээлийн дүнг засварын дараах үнэлгээнд харьцуулсан хувь (ЗҮХ). "
                   "Бэлэн мөнгө гаргаж авах дахин санхүүжилтэд ихэвчлэн 70–75%. "
                   "Банкаасаа лавлана уу."),
    "h_post_rate": ("Yearly interest rate on the new 30-year loan. Use the rate your lender "
                    "quotes today; rates change often.",
                    "Шинэ 30 жилийн зээлийн жилийн хүү. Банкны өнөөдрийн санал болгож буй "
                    "хүүг оруулна уу; хүү байнга өөрчлөгддөг."),
    "h_refi_type": ("Cash-Out: borrow the full % and take cash back out. "
                    "Rate/Term: borrow enough to pay off the short-term loan plus the refinance closing costs, with no cash back.",
                    "Дахин санхүүжилт (бэлэн мөнгө гаргаж авах): зээлийг бүтэн хувиар авч, бэлэн мөнгө буцааж авна. "
                    "Дахин санхүүжилт (зөвхөн зээлийн нөхцөл солих): богино хугацааны зээл болон дахин санхүүжилтийн зардлыг төлөх хэмжээгээр зээлнэ, бэлэн мөнгө буцааж авахгүй."),
    "h_hold": ("From buying to selling.", "Худалдаж авснаас зарах хүртэлх хугацаа."),
    "h_profit_goal": ("The profit you want, as a % of the sale price.",
                      "Зарах үнийн хувиар хүсч буй ашиг."),
    "h_lender_fee": ("Up-front fee (points) the short-term lender charges, as a % of the loan.",
                     "Богино хугацааны зээлдүүлэгчийн урьдчилан авах шимтгэл (points), зээлийн хувиар."),
    "h_utilities": ("Power, water and gas while you own it.",
                    "Эзэмших хугацааны цахилгаан, ус, хийн зардал."),
    "h_upkeep": ("Lawn, cleaning, locks and alarms while it's empty.",
                 "Сул байх үеийн зүлэг, цэвэрлэгээ, цоож, дохиоллын зардал."),
    "h_dscr_min": ("The lowest DSCR (rent ÷ PITIA) your lender will accept. For 1–4 unit "
                   "rentals, Fannie Mae and Freddie Mac don't use DSCR; DSCR loans come from "
                   "private lenders, who set their own minimum, often 1.00. For apartment "
                   "buildings with 5 or more units, Fannie Mae and Freddie Mac want at least "
                   "1.25x (Freddie Mac: 1.20x in top markets), counted as rent left after "
                   "expenses and repair reserves ÷ yearly loan payment. Ask your lender.",
                   "Банкны зөвшөөрдөг хамгийн бага харьцаа (түрээсийн төлбөр ÷ мортгэйжийн сарын төлбөр). 1–4 айлын "
                   "түрээсийн байранд Fannie Mae, Freddie Mac энэ харьцааг ашигладаггүй; ийм "
                   "зээлийг хувийн зээлдүүлэгчид олгодог бөгөөд доод харьцааг өөрсдөө "
                   "тогтоодог, ихэвчлэн 1.00. 5 ба түүнээс дээш айлын орон сууцны барилгад "
                   "Fannie Mae, Freddie Mac хамгийн багадаа 1.25x (Freddie Mac: томоохон зах "
                   "зээлд 1.20x) шаарддаг бөгөөд үүнийг зардлын дараах түрээсийн орлого ÷ "
                   "зээлийн төлбөрөөр тооцдог. Банкнаасаа лавлана уу."),
    "h_tax_yr": ("Leave blank to use the state average. Type the exact yearly tax "
                 "for this property if you know it.",
                 "Хоосон орхивол муж улсын дундажийг ашиглана. Энэ үл хөдлөх эд хөрөнгийн "
                 "жилийн татварыг мэдэж байвал яг дүнгээр нь оруулна уу."),
    "h_ins_yr": ("Leave blank to use the state average. Type your insurance quote "
                 "for this property if you have one.",
                 "Хоосон орхивол муж улсын дундажийг ашиглана. Энэ үл хөдлөх эд хөрөнгийн "
                 "даатгалын үнийн саналтай бол оруулна уу."),
    "h_hoa": ("Leave blank to use the state and property-type default.",
              "Хоосон орхивол муж болон байрны төрлийн үндсэн дүнг ашиглана."),
    "h_fees": ("Optional. What the lender charges to make the loan (for BRRR, the new loan): "
               "origination, underwriting, processing - section A of your Loan Estimate. Empty "
               "uses a sample from a real closing. It counts in your closing costs and in the "
               "estimated APR. Title, appraisal and recording fees don't count toward APR.",
               "Заавал биш. Зээлдүүлэгчийн зээл олгоход авах шимтгэл, хураамж (АЗТД-д шинэ "
               "зээлийн): зээл олгох, зээлийн шинжилгээ, бүрдүүлэлтийн - Loan Estimate-ийн A хэсэг. "
               "Хоосон орхивол бодит хэлцлийн жишээ дүнг ашиглана. Энэ нь зээл олгохтой холбоотой "
               "зардал болон зээлийн бодит өртөгт (APR) орно. Үл хөдлөх хөрөнгийн гэрчилгээний "
               "даатгал, хөрөнгийн үнэлгээ, улсын тэмдэгтийн хураамж APR-т орохгүй."),
    "h_points": ("Each point costs 1% of the loan (for BRRR, the new loan) "
                 "and lowers your rate by about 0.25%.",
                 "Нэг оноо зээлийн 1%-тай тэнцэх үнэтэй (АЗТД-д шинэ зээлийн) "
                 "бөгөөд хүүг ойролцоогоор 0.25%-иар бууруулна."),

        # --- verdict + tiles ---
    "verdict": ("Investor verdict", "Хөрөнгө оруулагчийн шийдвэр"),
    "v_HARD REJECT": ("HARD REJECT", "Шууд татгалзах"),
    "v_REJECT": ("REJECT", "Татгалзах"),
    "v_NEGOTIATE": ("NEGOTIATE", "Нөхцөл тохиролцох"),
    "v_ACCEPT": ("ACCEPT", "Худалдан авах"),
    "v_BUY": ("BUY", "Худалдан авах"),
    "v_why_half": ("Return too low: {x} a year, below half your goal ({h})",
                   "Өгөөж хангалтгүй: жилийн өгөөж {x}, таны зорилтын хагас {h}"),
    "v_why_loss": ("Loses money: net profit {x}", "Алдагдалтай: цэвэр ашиг {x}"),
    "v_why_margin": ("Profit is {x} of the sale price, below the 10% minimum",
                     "Ашиг хангалтгүй: зарах үнийн {x}, доод хэмжээ 10%"),
    "v_why_dscr": ("Lender won't fund: rent ÷ PITIA {d}x is below {m}x",
                   "Банк зээл олгохгүй: түрээс / сарын төлбөрийн харьцаа {d}x, доод шаардлага {m}x"),
    "t_return": ("Yearly return", "Жилийн өгөөж"),
    "t_dscr": ("DSCR (rent ÷ PITIA)", "Түрээс / сарын төлбөрийн харьцаа"),
    "t_coc": ("First-year cash return", "Эхний жилийн бэлэн мөнгөний өгөөж"),
    "t_cash_left": ("Your money still in the property", "Үлдэгдэл хөрөнгө оруулалт"),
    # --- BRRR cost breakdown (Nov 24, 2026) ---
    "bk_purchase": ("At purchase", "Худалдан авахад"),
    "bk_down": ("Down payment (price − short-term loan)",
                "Урьдчилгаа төлбөр (үнэ − богино хугацааны зээл)"),
    "bk_rehab": ("While repairing ({m} months, paid monthly)",
                 "Засварын үед ({m} сар, сар бүр төлнө)"),
    "bk_hm_int": ("Short-term loan interest", "Богино хугацааны зээлийн хүү"),
    "bk_carry": ("Property tax, insurance, HOA (no rent yet)",
                 "Үл хөдлөх хөрөнгийн албан татвар, даатгал, СӨХ төлбөр (түрээсгүй үе)"),
    "bk_rehab_total": ("Paid while repairing", "Засварын үед төлсөн"),
    "bk_wait": ("Rented, before the refinance (months {a} to {b})",
                "Түрээслүүлж, дахин санхүүжилт хүлээх үе ({a}–{b} сар)"),
    "bk_wait_rent": ("Rent left after expenses and repair savings",
                     "Зардал, засварын нөөцийн дараах түрээсийн орлого"),
    "bk_wait_total": ("Net while waiting", "Хүлээх үеийн цэвэр дүн"),
    "bk_refi": ("At the refinance (month {m})", "Дахин санхүүжилтийн үед ({m} {o} сар)"),
    "bk_payoff": ("Pay off the short-term loan", "Богино хугацааны зээлийг төлөх"),
    "bk_refi_cost": ("Refinance closing costs ({x}, includes lender fees)",
                     "Дахин санхүүжилтийн зардал ({x}, зээлийн шимтгэл, хураамжийг багтаасан)"),
    # --- Rental cost breakdown (Nov 25, 2026) ---
    "rk_down": ("Down payment", "Урьдчилгаа төлбөр"),
    "rk_year1": ("Year 1 (paid monthly)", "Эхний жил (сар бүр төлнө)"),
    "rk_vacancy": ("Empty months ({x} of rent)", "Сул байх сарууд (түрээсийн {x})"),
    "rk_tax": ("Property tax", "Үл хөдлөх хөрөнгийн албан татвар"),
    "rk_ins": ("Insurance", "Даатгал"),
    "rk_hoa": ("HOA", "СӨХ төлбөр"),
    "rk_maint": ("Maintenance ({x} of rent)", "Засвар үйлчилгээ (түрээсийн {x})"),
    "rk_mgmt": ("Property management ({x} of rent)", "Үл хөдлөх хөрөнгийн менежмент (түрээсийн {x})"),
    "rk_capex": ("Saved for big repairs ({x} of rent)", "Томоохон засварын нөөц (түрээсийн {x})"),
    "rk_cf1": ("Year 1 cash flow", "Эхний жилийн мөнгөн гүйлгээ"),
    "rk_sale": ("When you sell (end of year {n})", "Зарах үед ({n} жилийн эцэст)"),
    "rk_sale_price": ("Sale price (value grows {x} a year for {n} years)",
                      "Борлуулах үнэ (үнэ цэнэ {n} жилийн турш жил бүр {x} өснө)"),
    "rk_selling": ("Selling costs ({x})", "Борлуулалтын зардал ({x})"),
    "rk_payoff": ("Pay off the loan balance", "Зээлийн үлдэгдлийг төлөх"),
    "rk_note": ("Years 2 and later: rent, costs and repair savings grow each year; the loan "
                "payment stays the same. The Cash flow table shows every year.",
                "2 дахь жилээс хойш түрээс, зардал, засварын нөөц жил бүр өснө; зээлийн "
                "төлбөр өөрчлөгдөхгүй. Жил бүрийн тоог Мөнгөн гүйлгээний хүснэгтээс харна уу."),
    # --- Flip cost breakdown (Nov 25, 2026) ---
    "fk_holding": ("While fixing and selling ({m} months, paid monthly)",
                   "Засварлаж, зарах хугацаанд ({m} сар, сар бүр төлнө)"),
    "fk_util": ("Utilities", "Ашиглалтын зардал"),
    "fk_upkeep": ("Upkeep & security", "Арчилгаа, хамгаалалт"),
    "fk_sale": ("At the sale", "Зарах үед"),
    "fk_cash_back": ("Cash back from the sale", "Борлуулалтаас танд буцаж ирэх мөнгө"),
    "fk_profit_how": ("cash back − cash you put in", "буцаж ирэх мөнгө − оруулсан бэлэн мөнгө"),
    "fk_note": ("Selling costs are paid out of the sale money at closing, like the loan "
                "payoff, so they are not part of the cash you put in. Return on cash: "
                "net profit ÷ cash you put in = {r}. Yearly return: that × (12 ÷ {m} months) "
                "= {y}.",
                "Борлуулалтын зардлыг зээлийн үлдэгдлийн нэгэн адил хэлцэл хаах үед "
                "борлуулалтын мөнгөнөөс төлдөг тул оруулсан бэлэн мөнгөнд ороогүй. "
                "Оруулсан мөнгөний өгөөж: цэвэр ашиг ÷ оруулсан бэлэн мөнгө = {r}. Жилийн "
                "өгөөж: үүнийг × (12 ÷ {m} сар) = {y}."),
    # --- Fannie Mae / Freddie Mac view (Nov 29, 2026) ---
    "ag_head": ("Fannie Mae / Freddie Mac view", "Fannie Mae / Freddie Mac-ийн тооцоо"),
    "ag_intro": ("Agency loans on 1–4 unit investment properties don't use DSCR. They count "
                 "75% of the rent, take away the full PITIA, and then check your own income "
                 "and debts.",
                 "1–4 айлын хөрөнгө оруулалтын байрны агентлагийн зээлд түрээс / сарын "
                 "төлбөрийн харьцааг ашигладаггүй. Түрээсийн 75%-иас сарын төлбөрийг бүтнээр "
                 "хасаад, таны өөрийн орлого, өрийг шалгадаг."),
    "ag_rent": ("Rent / mo", "Сарын түрээс"),
    "ag_75": ("Counted rent (75%)", "Тооцох түрээс (75%)"),
    "ag_pitia": ("Monthly payment (PITIA)", "Сарын төлбөр (үндсэн зээл, хүү, татвар, даатгал, СӨХ)"),
    "ag_net": ("Net rental income / mo", "Түрээсийн цэвэр орлого / сар"),
    "ag_gain": ("{x} a month is added to your income.", "Сард {x} таны орлогод нэмэгдэнэ."),
    "ag_loss": ("{x} a month is counted as a debt in your debt-to-income ratio.",
                "Сард {x} таны өр, орлогын харьцаанд өр болж тооцогдоно."),
    "ag_p_purchase": ("purchase", "худалдан авалт"),
    "ag_p_rate_term": ("rate/term refinance", "зөвхөн нөхцөл солих дахин санхүүжилт"),
    "ag_p_cash_out": ("cash-out refinance", "бэлэн мөнгө гаргах дахин санхүүжилт"),
    "ag_ltv": ("The loan is {x} of the property's value. For a {u}-unit investment property "
               "({p}), Fannie Mae and Freddie Mac lend up to {c} of the value. ",
               "Зээлийн хэмжээ байрны үнэ цэнийн {x} байна. {u} айлын хөрөнгө оруулалтын байрны "
               "хувьд ({p}) Fannie Mae, Freddie Mac байрны үнэ цэнийн {c} хүртэл зээл олгодог. "),
    "ag_ltv_ok": ("Your loan is within that limit.", "Таны зээл энэ хязгаарт багтаж байна."),
    "ag_ltv_bad": ("Your loan is over that limit.", "Таны зээл энэ хязгаараас хэтэрсэн байна."),
    "ag_income": ("Your monthly income", "Таны сарын орлого"),
    "ag_debts": ("Your other monthly debts", "Бусад сарын өр төлбөр"),
    "h_ag_income": ("Optional. Gross monthly income (before taxes) of everyone on the loan.",
                    "Заавал биш. Зээлд хамрагдах бүх хүний татвар суутгахаас өмнөх сарын "
                    "нийт орлого."),
    "h_ag_debts": ("Optional. Minimum monthly payments: your own home's payment or rent, car "
                   "loans, student loans, credit cards. Don't include this property.",
                   "Заавал биш. Сарын доод төлбөрүүд: өөрийн орон сууцны төлбөр эсвэл түрээс, "
                   "автомашины зээл, оюутны зээл, зээлийн карт. Энэ байрыг бүү оруулаарай."),
    "ag_b_gain": ("+ Net rental income (this property)", "+ Түрээсийн цэвэр орлого (энэ байр)"),
    "ag_b_inc_total": ("Income counted", "Тооцох орлого"),
    "ag_b_loss": ("+ Net rental loss (this property)", "+ Түрээсийн цэвэр алдагдал (энэ байр)"),
    "ag_b_debt_total": ("Monthly debts counted", "Тооцох сарын өр"),
    "ag_b_dti": ("Debt-to-income = {d} ÷ {i}", "Өр, орлогын харьцаа = {d} ÷ {i}"),
    "ag_dti_need": ("Type your monthly income to see your debt-to-income ratio.",
                    "Өр, орлогын харьцааг харахын тулд сарын орлогоо оруулна уу."),
    "ag_dti_OK36": ("Debt-to-income {x}: within Fannie Mae's 36% limit.",
                    "Өр, орлогын харьцаа {x}: Fannie Mae-ийн 36%-ийн хязгаарт багтаж байна."),
    "ag_dti_OK45": ("Debt-to-income {x}: over 36%. Fannie Mae allows up to 45% if your credit score and reserves (savings left after closing) meet its Eligibility Matrix, or up to 50% if Desktop Underwriter (Fannie Mae's automated approval system) approves the loan.",
        'Өр, орлогын харьцаа {x}: 36%-иас их байна. Fannie Mae-ийн журмаар таны credit score (зээлийн түүхийн оноо) болон reserves (зээл авсны дараа дансанд үлдэх нөөц мөнгө) шаардлага хангавал 45% хүртэл зөвшөөрнө. Desktop Underwriter (Fannie Mae-ийн автомат шалгалтын систем) зөвшөөрвөл 50% хүртэл болно.'),
    "ag_dti_OK50": ("Debt-to-income {x}: over 45%. Possible only if Desktop Underwriter (Fannie Mae's automated approval system) approves the loan; the limit is 50%.",
        'Өр, орлогын харьцаа {x}: 45%-иас их байна. Зөвхөн Desktop Underwriter (Fannie Mae-ийн автомат шалгалтын систем) зөвшөөрвөл боломжтой; дээд хязгаар 50%.'),
    "ag_dti_OVER": ("Debt-to-income {x}: over Fannie Mae's 50% maximum. Not eligible.",
                    "Өр, орлогын харьцаа {x}: Fannie Mae-ийн 50%-ийн дээд хязгаараас их. "
                    "Шаардлага хангахгүй."),
    "bk_note": ("What you pay while repairing comes from your pocket too. It isn't in "
                "\"money still in the property\", but it is counted in the yearly return "
                "and the cash flow table. Your equity is not cash you pay: it comes back "
                "to you when you sell, as cash from the sale.",
                "Засварын үед төлсөн зардлыг мөн өөрийн мөнгөөр төлнө. Энэ нь үлдэгдэл "
                "хөрөнгө оруулалтад ороогүй ч жилийн өгөөж болон мөнгөн гүйлгээний "
                "хүснэгтэд тооцогдсон. Өөрийн хөрөнгө нь таны төлөх мөнгө биш: зарах үед "
                "борлуулалтаас орох мөнгө болж танд буцаж ирнэ."),
    "bk_eq_head": ("Your equity after the refinance",
                   "Дахин санхүүжилтийн дараах таны өөрийн хөрөнгө"),
    "bk_equity": ("Your equity (value − new loan)", "Таны өөрийн хөрөнгө (байрны үнэ цэнэ − шинэ зээл)"),
    "bk_eq_left": ("of which: your money still in", "үүнээс: таны оруулсан үлдэгдэл хөрөнгө оруулалт"),
    "bk_eq_extra": ("of which: cash taken out beyond what you put in",
                    "үүнээс: оруулснаас илүү гаргаж авсан мөнгө"),
    "bk_eq_created": ("of which: value the repairs created",
                      "үүнээс: засвараар бий болсон үнэ цэнэ"),
    "t_margin": ("Profit as % of sale price", "Ашиг, зарах үнийн %"),
    "t_net_profit": ("Net profit", "Цэвэр ашиг"),
    "t_max_pay": ("Most you should pay", "Төлж болох дээд үнэ"),
    "c_goal": ("your goal {x}%", "таны зорилт {x}%"),
    "c_bank": ("your lender minimum {m}x", "банкны шаардах доод харьцаа {m}x"),
    "c_pitia": ("rent {rent} ÷ PITIA {pitia}", "түрээс {rent} ÷ сарын төлбөр {pitia}"),
    "c_coc": ("of the cash you put in", "оруулсан бэлэн мөнгөнөөс"),
    "c_coc_amt": ("of the {x} you put in", "оруулсан {x} бэлэн мөнгөнөөс"),
    "b_down": ("Down payment", "Урьдчилгаа төлбөр"),
    "b_closing": ("Closing costs", "Зээл олгохтой холбоотой зардал"),
    "b_repairs": ("Repairs", "Засварын зардал"),
    "b_points": ("Points", "Хүү бууруулах оноо"),
    # --- Cash-out refinance waiting periods (Dec 9, 2026) ---
    # Fannie Mae Selling Guide B2-1.3-03 (12/10/2025) and B2-1.3-02 (10/08/2025);
    # Freddie Mac Guide 4301.5. Mongolian: "зээлийн гэрээ" (Иргэний хууль),
    # "өмчлөх эрх ... улсын бүртгэл" (Эд хөрөнгийн эрхийн улсын бүртгэлийн тухай хууль, 2018).
    # No official Mongolian term for "delayed financing": kept in English with an explanation.
    "sw_lien12": ("**You can't do a cash-out refinance at month {m}.**\n\n"
                  "**Why:** With a Fannie Mae or Freddie Mac loan, a cash-out refinance is "
                  "allowed from month {e} (Fannie Mae Selling Guide B2-1.3-03; Freddie Mac "
                  "Guide 4301.5).",
                  "**{m} {o} сард бэлэн мөнгө гаргаж авахын тулд дахин санхүүжилт авах "
                  "боломжгүй.**\n\n"
                  "**Яагаад:** Fannie Mae, Freddie Mac-ийн зээлээр бэлэн мөнгө гаргаж авах бол "
                  "{e} {oe} сараас эхлэн боломжтой (Fannie Mae Selling Guide B2-1.3-03; Freddie "
                  "Mac Guide 4301.5)."),
    "sw_if_wait": ("**If you wait:** {n} more months add {x} in short-term loan interest "
                   "({mo} a month). Once the repairs are done, you can rent the property out "
                   "while you wait.",
                   "**Хүлээвэл:** {n} сар илүү хүлээхэд богино хугацааны зээлийн хүүд {x} нэмж "
                   "төлнө (сард {mo}). Засвар дууссаны дараа хүлээх хугацаандаа байраа "
                   "түрээслүүлж болно."),
    "sw_options_lien12": ("**Other options:**\n\n"
                          "- Rate/Term: no waiting period, but almost no cash back (at most 1% "
                          "of the new loan or $2,000, whichever is more) (Fannie Mae Selling "
                          "Guide B2-1.3-02).\n"
                          "- DSCR loan: each lender has its own rules. Ask your lender.",
                          "**Өөр боломж:**\n\n"
                          "- Зөвхөн зээлийн нөхцөл солих: хүлээх хугацаа байхгүй, гэхдээ бэлэн "
                          "мөнгө бараг буцааж авахгүй (шинэ зээлийн 1% эсвэл $2,000-ын аль их нь) "
                          "(Fannie Mae Selling Guide B2-1.3-02).\n"
                          "- DSCR зээл: зээлдүүлэгч бүрийн журам өөр. Зээлдүүлэгчээсээ лавлана уу."),
    "sw_cash6": ("**You can't do a cash-out refinance at month {m}.**\n\n"
                 "**Why:** You bought without a short-term loan. With a Fannie Mae or Freddie "
                 "Mac loan, a cash-out refinance is allowed from month {e} (Fannie Mae Selling "
                 "Guide B2-1.3-03; Freddie Mac Guide 4301.5).",
                 "**{m} {o} сард бэлэн мөнгө гаргаж авахын тулд дахин санхүүжилт авах "
                 "боломжгүй.**\n\n"
                 "**Яагаад:** Та богино хугацааны зээлгүйгээр худалдаж авсан. Fannie Mae, Freddie "
                 "Mac-ийн зээлээр бэлэн мөнгө гаргаж авах бол {e} {oe} сараас эхлэн боломжтой "
                 "(Fannie Mae Selling Guide B2-1.3-03; Freddie Mac Guide 4301.5)."),
    "sw_options_cash6": ("**Other options:**\n\n"
                         "- Delayed financing (Fannie Mae): allowed sooner when no mortgage was "
                         "used to buy, but the new loan can be no more than what you paid plus "
                         "the new loan's closing costs. Ask your lender.",
                         "**Өөр боломж:**\n\n"
                         "- Delayed financing (Fannie Mae): ипотекийн зээлгүйгээр худалдаж авсан "
                         "бол эртхэн боломжтой. Гэхдээ шинэ зээл нь таны төлсөн үнэ дээр шинэ зээл "
                         "олгохтой холбоотой зардлыг нэмсэн дүнгээс илүүгүй. Зээлдүүлэгчээсээ "
                         "лавлана уу."),
    "all_cash_out": ("All cash out", "Оруулсан мөнгөө бүрэн буцааж авсан"),
    "c_no_cash_left": ("no cash left in the deal", "хөрөнгө оруулалтаа бүрэн гаргаж авсан"),
    "c_refi_more": ("You got all your money back, plus {x}",
                    "Оруулсан мөнгөө бүрэн буцааж авсан, нэмээд {x}"),
    "c_of_invested": ("You put in {x}; refinance gave back {y}",
                      "Та {x} оруулсан; дахин санхүүжилтээр {y} буцааж авсан"),
    "c_refi_paid": ("You put in {x}; you paid {y} more at the refinance",
                    "Та {x} оруулсан; дахин санхүүжилтийн үед {y} нэмж төлсөн"),
    "c_flip_months": ("{n}-month flip, as a yearly rate", "{n} сарын өгөөжийг жилээр тооцсон"),
    "c_holding": ("holding {x} / mo", "эзэмших зардал {x} / сар"),
    "c_vs_asking": ("vs {x} asking", "худалдагчийн зарах үнэ {x}"),
    "c_bank_sets": ("the bank test sets this · asking {x}", "худалдагчийн зарах үнэ {x}"),
    "c_goal_sets": ("your goal sets this · asking {x}", "худалдагчийн зарах үнэ {x}"),
                 
    "c_price_cant_fix": ("based on your goal: Most you should pay can't fix the bank test",
                         "Таны зорилгод үндэслэсэн: Төлж болох дээд үнээр банкны шалгуурыг засах боломжгүй"),
    "na": ("n/a", "Хамаарахгүй"),
    "c_all_back": ("you get all your cash back at refi",
                   "дахин санхүүжилтээр бүх мөнгөө буцааж авна"),
    "none": ("none", "Байхгүй"),
    "c_no_price": ("no price meets the target", "зорилтод хүрэх үнэ байхгүй"),

    # --- pop-ups ---
    "what_mean": ("What does this mean?", "Энэ юу гэсэн үг вэ?"),
    "p_return": (
        "**{irr} a year** is your average yearly return on the cash you put in.\n\n"
        "**After inflation: {real} a year.** Prices rise about {infl} a year, so future "
        "dollars buy less. This is what your return is worth in today's money.\n\n"
        "**Total profit over {years} years:** {profit}, or {real_profit} in today's dollars.",
        "**Жилд {irr}** нь таны оруулсан бэлэн мөнгөний дундаж жилийн өгөөж.\n\n"
        "**Инфляцийн дараа: жилд {real}.** Үнэ жилд ойролцоогоор {infl}-иар өсөх тул "
        "ирээдүйн доллараар бага зүйл худалдан авна. Энэ нь таны өгөөжийн өнөөгийн "
        "мөнгөөр илэрхийлсэн үнэ цэнэ.\n\n"
        "**{years} жилийн нийт ашиг:** {profit}, өнөөгийн мөнгөөр {real_profit}.",
    ),
    "when_rental": ("in year 1", "эхний жилд"),
    "when_brrr": ("after the refi", "дахин санхүүжилтийн дараа"),
    "p_dscr": (
        "This is how DSCR lenders measure it, {when}: monthly rent **{rent}** ÷ PITIA "
        "**{pitia}** = **{x}x**.\n\n"
        "PITIA = loan payment {pi} + property tax {tax} + insurance {ins} + HOA {hoa}.\n\n"
        "Your lender minimum is **{m}x**; 1.25x is strong. Below 1.00x, the rent doesn't "
        "cover the monthly payment.",
        "Банк үүнийг {when} ингэж тооцдог: сарын түрээс **{rent}** ÷ сарын төлбөр "
        "**{pitia}** = **{x}x**.\n\n"
        "Сарын төлбөр = зээлийн үндсэн төлбөр ба хүү {pi} + үл хөдлөх эд хөрөнгийн албан "
        "татвар {tax} + даатгал {ins} + СӨХ төлбөр {hoa}.\n\n"
        "Банкны шаардах доод харьцаа **{m}x**; 1.25x бол хангалттай. 1.00x-ээс бага бол "
        "түрээс сарын төлбөрийг бүрэн нөхөхгүй.",
    ),
    "p_coc_pos": (
        "In year 1 you keep **{x}** of the cash you put in, after the loan, expenses and "
        "money set aside for big repairs.",
        "Эхний жилд зээлийн төлбөр, холбогдох зардал болон засварын нөөцийг хассаны дараа "
        "танд ойролцоогоор **{amt}** үлдэнэ. Энэ нь таны оруулсан бэлэн мөнгөний **{x}** юм.",
    ),
    "p_coc_neg": (
        "In year 1 the rent doesn't cover everything: you add about **{x}** of the cash you "
        "put in, to pay the loan, expenses and money set aside for big repairs.",
        "Эхний жилд түрээсийн орлого зээлийн төлбөр, холбогдох зардал болон засварын нөөцийг "
        "нөхөхгүй тул та өөрийн мөнгөнөөс ойролцоогоор **{amt}** нэмж төлнө. Энэ нь таны оруулсан "
        "бэлэн мөнгөний **{x}** юм.",
    ),
    "g_rental": ("hits your {x}% goal and passes the bank test",
                 "таны {x}% зорилтод хүрч, банкны шалгуурыг давах"),
    "g_brrr": ("still hits your {x}% goal", "таны {x}% зорилтод хүрэх"),
    "g_flip": ("still leaves your target profit after repairs, loan and selling costs",
               "засвар, зээл, борлуулалтын зардлын дараа зорилтот ашгаа хадгалах"),
    "p_max": ("**{price}** is the highest price that {goal}. Pay more and the numbers stop working.",
              "**{price}** бол {goal} хамгийн өндөр үнэ. Үүнээс илүү төлбөл тооцоо таарахгүй."),
    "pm_goal": ("The seller is asking **{asking}**. Don't pay more than **{price}**: above that, "
                "your yearly return falls below your **{goal}%** goal.",
                "Худалдагчийн зарах үнэ **{asking}**. Таны төлөх дээд үнэ **{price}**: "
                "үүнээс их төлбөл жилийн өгөөж таны **{goal}%** зорилтод хүрэхгүй."),
    "pm_bank": ("The seller is asking **{asking}**. Don't pay more than **{price}**: above that, "
                "the loan gets too big and fails the bank test (rent must cover PITIA {m}x).",
                "Худалдагчийн зарах үнэ **{asking}**. Таны төлөх дээд үнэ **{price}**: "
                "үүнээс их төлбөл зээл томорч, банкны шалгуурыг (түрээс / сарын төлбөрийн "
                "харьцаа {m}x) давахгүй."),
    "pm_flip": ("The seller is asking **{asking}**. Don't offer more than **{price}**: above that, "
                "after repairs, loan, holding and selling costs your profit falls below your "
                "**{goal}%** goal.",
                "Худалдагчийн зарах үнэ **{asking}**. Таны санал болгох дээд үнэ **{price}**: "
                "үүнээс их төлбөл засвар, зээл, эзэмших болон борлуулалтын зардлын дараа ашиг "
                "таны **{goal}%** зорилтод хүрэхгүй."),

    # --- points sentence ---
    "p_points": (
        "Paying **{cost}** lowers your rate from {frm}% to **{to}%** and saves **{save} a month**. "
        "The monthly savings pay it back in **{be} months** (you plan to hold {hold}).",
        "**{cost}** төлснөөр хүү {frm}%-иас **{to}%** болж буурч, сард **{save}** хэмнэнэ. "
        "Сарын хэмнэлт үүнийг **{be} сард** нөхнө (та {hold} сар эзэмшихээр төлөвлөж байна).",
    ),
    "p_points_brrr": (
        "Paying **{cost}** lowers your new loan's rate from {frm}% to **{to}%** and saves "
        "**{save} a month**. The monthly savings pay it back in **{be} months**. You pay the "
        "new loan for {hold} months: {total} months owned, minus the {r} months before the "
        "refinance.",
        "**{cost}** төлснөөр шинэ зээлийн хүү {frm}%-иас **{to}%** болж буурч, сард "
        "**{save}** хэмнэнэ. Сарын хэмнэлт үүнийг **{be} сард** нөхнө. Та шинэ зээлийг {hold} "
        "сар төлнө: нийт эзэмших {total} сараас дахин санхүүжилтээс өмнөх {r} сарыг хассан.",
    ),
    "p_worth": (" Worth it.", " Ашигтай."),
    "p_no_fund": (
        " Even with points, rent ÷ PITIA is {d1}x, still below your lender's minimum of "
        "{m}x, so these points don't get this deal funded.",
        " Оноотой ч түрээс / сарын төлбөрийн харьцаа {d1}x байх тул банкны доод "
        "шаардлагыг ({m}x) хангахгүй. Иймд эдгээр оноо зээл авах боломжийг бүрдүүлэхгүй.",
    ),
    "p_fund": (
        " Without points, rent ÷ PITIA would be {d0}x, below your lender's minimum of "
        "{m}x. With them it's {d1}x: these points are what get this deal funded.",
        " Оноогүй бол түрээс / сарын төлбөрийн харьцаа {d0}x байх тул банкны доод "
        "шаардлагыг ({m}x) хангахгүй. Оноотой бол {d1}x болж хангана: энэ оноо л зээл "
        "авах боломжийг бүрдүүлж байна.",
    ),
    "p_not_worth": (
        " The monthly savings alone won't repay it before you sell. A lower rate also pays "
        "down more of your loan, so check your Yearly return above to see the full effect.",
        " Та зарахаасаа өмнө оноонд төлсөн мөнгөө сарын хэмнэлтээр буцааж олж амжихгүй. "
        "Гэхдээ зарах үед зээлийн үлдэгдэл бага байх тул Жилийн өгөөжийг харна уу.",
    ),

    # --- tabs ---
    "tab_inv": ("Investor view", "Хөрөнгө оруулагчийн хувьд"),
    "tab_lend": ("Lender view", "Зээлдүүлэгчийн хувьд"),
    "tab_sens": ("Sensitivity", "Өгөөжид нөлөөлөх хүчин зүйлс"),
    "tab_cf": ("Cash flow table", "Мөнгөн гүйлгээний хүснэгт"),

    # --- investor view ---
    "why": ("Why this verdict", "Шийдвэрийн шалтгаан"),
    "fix": ("What would make it work", "Юуг өөрчилбөл болох вэ"),
    "k_profit": ("Profit test: {x} after all costs", "Ашгийн шалгуур: бүх зардлын дараа {x}"),
    "k_min_profit": ("Minimum profit test: {x} of the sale price. Needs at least 10%.",
                     "Ашгийн доод хязгаар: зарах үнийн {x}. Дор хаяж 10% байх ёстой."),
    "k_profit_goal": ("Profit goal: {x} of the sale price. Your goal is {goal}%.",
                      "Ашгийн зорилт: зарах үнийн {x}. Таны зорилт {goal}%."),
    "k_bank": ("Bank test: rent ÷ PITIA is {x}x. Your lender minimum is {m}x.",
               "Банкны шалгуур: түрээс / сарын төлбөрийн харьцаа {x}x. "
               "Банкны шаардах доод харьцаа {m}x."),
    "major_rehab": ("Rehab adds space or is a major rehabilitation",
                    "Засвар талбай нэмэх эсвэл их засвар"),
    "h_major_rehab": ("California reassesses only new construction: added space, or a "
                      "rehab so major the home is like new (Rev. & Tax. Code §70). "
                      "Tick it and tax after the refinance is on the value after repairs. "
                      "Normal repairs keep the tax on the purchase price.",
                      "Калифорнид зөвхөн шинэ барилга угсралтын ажлыг дахин үнэлдэг: "
                      "талбай нэмэх, эсвэл байрыг шинэ мэт болгох их засвар "
                      "(Rev. & Tax. Code §70). Сонговол дахин санхүүжилтийн дараах "
                      "татварыг засварын дараах үнэ цэнээр бодно. Энгийн засварын үед татвар "
                      "худалдан авсан үнээр хэвээр байна."),
    "il_reassess": ("Illinois: after the repairs, property tax is on the value after repairs "
                    "(35 ILCS 200/9-180).",
                    "Иллинойс: засварын дараа үл хөдлөх эд хөрөнгийн албан татварыг засварын "
                    "дараах үнэ цэнээр бодно (35 ILCS 200/9-180)."),
    "k_tax_arv": ("Property tax once the repairs are done: {x} a year, on the value after repairs.",
                  "Засвар дууссаны дараах үл хөдлөх эд хөрөнгийн албан татвар: жилд {x}, "
                  "засварын дараах үнэ цэнээр."),
    "k_sale_only": ('Cash flow is negative every year for all {n} years: the rent does not cover the costs. So all the profit comes from selling the property. If prices rise less than assumed, the profit shrinks or turns into a loss.',
        '{n} жилийн турш жил бүр мөнгөн гүйлгээ сөрөг байна: түрээсийн орлого зардлаа нөхөхгүй. Иймд ашиг бүхэлдээ байраа зарахаас бүрдэнэ. Байрны үнэ тооцоолсноос бага өсвөл ашиг багасна, эсвэл алдагдал гарна.'),
    "k_split_title": ("Where the profit comes from", "Ашиг хэрхэн бүрдэх вэ"),
    "k_split_cf": ("Yearly cash flow, all years added up", "Жил бүрийн мөнгөн гүйлгээний нийлбэр"),
    "k_split_sale": ("Cash back at the refinance + money from the sale - the cash you put in",
                     "Дахин санхүүжилтээр буцааж авсан мөнгө + байр зарж авах мөнгө - таны оруулсан мөнгө"),
    "k_split_sale_rental": ("Money from the sale - the cash you put in",
                            "Байр зарж авах мөнгө - таны оруулсан мөнгө"),
    "k_split_total": ("Total profit", "Нийт ашиг"),
    "k_split": ('Where the profit comes from: total yearly cash flow {cf} + (refinance cash and sale proceeds minus the cash you put in) {sale} = total profit {total}.',
        'Ашиг хэрхэн бүрдэх вэ: жил бүрийн мөнгөн гүйлгээний нийлбэр {cf} + (дахин санхүүжилтээр буцааж авсан мөнгө ба байр зарж авах мөнгөнөөс таны оруулсан мөнгийг хассан дүн) {sale} = нийт ашиг {total}.'),
    "k_split_rental": ('Where the profit comes from: total yearly cash flow {cf} + (sale proceeds minus the cash you put in) {sale} = total profit {total}.',
        'Ашиг хэрхэн бүрдэх вэ: жил бүрийн мөнгөн гүйлгээний нийлбэр {cf} + (байр зарж авах мөнгөнөөс таны оруулсан мөнгийг хассан дүн) {sale} = нийт ашиг {total}.'),
    # --- Return analysis and loan schedule tabs (Dec 4, 2026) ---
    "tab_ret": ("Return analysis", "Өгөөжийн шинжилгээ"),
    "tab_sch": ("Loan schedule", "Зээлийн эргэн төлөлтийн хуваарь"),
    "ret_intro": ("Year by year: what you receive, what the property is worth, what you still owe, "
                  "and how the sale and the return come out. Same numbers as the results above.",
                  "Жил бүрээр: таны авах мөнгө, байрны үнэ цэнэ, зээлийн үлдэгдэл, байраа зарах үеийн "
                  "дүн болон өгөөж. Дээрх үр дүнтэй ижил тоо."),
    "y0_title": ("Year 0: the cash you put in", "0 дэх жил: таны оруулах мөнгө"),
    "y0_down": ("Down payment ({x} of the price)", "Урьдчилгаа төлбөр (үнийн {x})"),
    "y0_st_loan": ("Minus the short-term loan", "Хасах нь богино хугацааны зээл"),
    "y0_total": ("Cash you put in (year 0)", "Таны оруулах мөнгө (0 дэх жил)"),
    "y0_note_rental": ("The closing lines are the same as the purchase on the Closing costs tab. Prepaid "
                       "insurance and interest and the escrow deposit (F, G) are not in year 0: they are "
                       "already counted in year 1's costs.",
                       "Зээл олгохтой холбоотой зардлын мөрүүд нь худалдан авалтын хүснэгттэй ижил. "
                       "Урьдчилан төлөх даатгал, хүү болон эскроу дансны төлбөр (F, G) 0 дэх жилд ороогүй: "
                       "тэдгээр нь 1 дэх жилийн зардалд аль хэдийн орсон."),
    "y0_note_brrr": ("The short-term loan pays most of the price; you pay the rest, the closing costs "
                     "(including the loan's points) and the repairs. The refinance cash back comes in "
                     "year 1. Interest and carrying costs while the property is empty are in year 1.",
                     "Богино хугацааны зээл үнийн ихэнхийг төлнө; үлдсэн хэсэг, зээл олгохтой холбоотой "
                     "зардал (зээлийн шимтгэлийг оруулаад), засварын зардлыг та төлнө. Дахин "
                     "санхүүжилтээр буцааж авах мөнгө 1 дэх жилд орно. Байр хоосон байх үеийн хүү, "
                     "зардал 1 дэх жилд орсон."),
    "y0_note_flip": ("For a flip, the cash you put in also covers the loan interest and holding costs "
                     "you pay until the sale. The selling costs come out of the sale price.",
                     "Засаж зарах төсөлд таны оруулах мөнгөнд зарах хүртэлх зээлийн хүү, эзэмших "
                     "хугацааны зардал мөн орно. Зарах үеийн зардлыг зарсан үнээс хасна."),
    "ret_by_year": ("Year by year", "Жил бүрээр"),
    "ret_year": ("Year", "Жил"),
    "ret_real": ("In today's dollars ({x} inflation)", "Өнөөгийн үнээр (инфляц {x})"),
    "ret_value": ("Property value", "Байрны үнэ цэнэ"),
    "ret_balance": ("Loan balance", "Зээлийн үлдэгдэл"),
    "ret_equity": ("Equity", "Өөрийн хөрөнгө"),
    "ret_cover": ("Rent left ÷ loan payments", "Зардлын дараах орлого ÷ зээлийн төлбөр"),
    "ret_total": ("Total", "Нийт"),
    "ret_by_year_note": ("Year 0 is the cash you put in. The last year's cash flow includes the money "
                         "from the sale (for BRRR, year 1 also includes the cash back at the refinance). "
                         "Equity = property value - loan balance. For BRRR, year 1 includes the repair months "
                         "(no rent) and the short-term loan, so its rent-left ratio is lower than "
                         "later years.",
                         "0 дэх жил нь таны оруулсан мөнгө. Сүүлийн жилийн мөнгөн гүйлгээнд байр зарж "
                         "авах мөнгө орсон (АЗТД-д 1 дэх жилд дахин санхүүжилтээр буцааж авсан мөнгө мөн "
                         "орсон). Өөрийн хөрөнгө = байрны үнэ цэнэ - зээлийн үлдэгдэл. АЗТД-д 1 дэх жилд "
                         "засварын хугацааны түрээсгүй сарууд болон богино хугацааны зээл орсон тул "
                         "харьцаа дараагийн жилүүдээс бага гарна."),
    "ret_exit": ("The sale", "Байр зарах"),
    "ret_grow_from": ("Value it grows from", "Өсөлтийн суурь үнэ цэнэ"),
    "ret_appr": ("Value growth per year", "Жилийн үнийн өсөлт"),
    "ret_years_grow": ("Years it grows", "Өсөх жил"),
    "ret_sale_price": ("Sale price", "Зарах үнэ"),
    "ret_sell_costs": ("Selling costs (line items)", "Зарах үеийн зардал (мөр бүрээр)"),
    "ret_payoff": ("Loan payoff", "Зээлийн үлдэгдлийг хаах"),
    "ret_net_sale": ("Cash from the sale", "Байр зарж авах мөнгө"),
    "ret_exit_note": ("Selling costs are the same lines as the Closing costs tab: commission and "
                      "transfer tax grow with the sale price, flat fees grow with inflation.",
                      "Зарах үеийн зардал нь Зээл олгохтой холбоотой зардал хэсгийн мөрүүдтэй ижил: "
                      "агентын шимтгэл, transfer tax зарах үнээс хамаарч, тогтмол хураамж инфляцаар өснө."),
    "ret_returns": ("Returns", "Өгөөж"),
    "ret_nominal": ("As paid", "Бодит төлсөн дүнгээр"),
    "ret_today": ("In today's dollars", "Өнөөгийн үнээр"),
    "ret_irr": ("Yearly return", "Жилийн өгөөж"),
    "ret_profit": ("Total profit", "Нийт ашиг"),
    "ret_returns_note": ("'In today's dollars' takes out {x} inflation a year, so you can compare it "
                         "with money today.",
                         "'Өнөөгийн үнээр' нь жилд {x} инфляцыг хассан дүн тул өнөөдрийн мөнгөтэй "
                         "харьцуулж болно."),
    "ret_flip_title": ("Profit from the flip", "Засаж зарах ашиг"),
    "ret_f_price": ("Purchase price", "Худалдан авах үнэ"),
    "ret_f_closing": ("Buying closing costs", "Зээл олгохтой холбоотой зардал"),
    "ret_f_points": ("Short-term loan points", "Богино хугацааны зээлийн шимтгэл"),
    "ret_f_interest": ("Short-term loan interest ({n} months)", "Богино хугацааны зээлийн хүү ({n} сар)"),
    "ret_f_holding": ("Holding costs ({n} months)", "Эзэмших хугацааны зардал ({n} сар)"),
    "ret_f_margin": ("Profit as % of sale price", "Ашиг, зарах үнийн %"),
    "ret_f_cash": ("Cash you put in", "Таны оруулсан мөнгө"),
    "ret_f_roi": ("Return on your cash", "Оруулсан мөнгөний өгөөж"),
    "ret_f_annual": ("As a yearly rate ({n}-month flip)", "Жилийн хувиар ({n} сарын төсөл)"),
    "ret_flip_note": ("A flip lasts months, so inflation is not taken out.",
                      "Засаж зарах төсөл хэдэн сар үргэлжлэх тул инфляцыг хасаагүй."),
    "sch_rental": ("Loan {x} at {r}, 30 years. You sell in year {n}; the balance then is paid off "
                   "from the sale.",
                   "Зээл {x}, хүү {r}, 30 жил. Та {n} дэх жилд зарна; тэр үеийн зээлийн үлдэгдлийг "
                   "зарсан мөнгөөр хаана."),
    "sch_brrr": ("Short-term loan {x} at {r}, interest only, until month {m}. Then the new loan {y} "
                 "at {q}, 30 years, pays it off. You sell in year {n}.",
                 "Богино хугацааны зээл {x}, хүү {r}, зөвхөн хүү төлнө, {m} дэх сар хүртэл. Дараа нь "
                 "шинэ зээл {y}, хүү {q}, 30 жил, түүнийг хаана. Та {n} дэх жилд зарна."),
    "sch_flip": ("Short-term loan {x} at {r}, interest only for {n} months, paid off from the sale.",
                 "Богино хугацааны зээл {x}, хүү {r}, {n} сар зөвхөн хүү төлж, зарсан мөнгөөр хаана."),
    "sch_by_year": ("By year", "Жилээр"),
    "sch_by_month": ("Month by month", "Сар бүрээр"),
    "sch_scroll": ("Scroll inside the table to see all {m} months.",
                   "Бүх {m} сарыг харахын тулд хүснэгтийг доош гүйлгэнэ үү."),
    "sch_month": ("Month", "Сар"),
    "sch_loan": ("Loan", "Зээл"),
    "sch_short": ("Short-term", "Богино хугацааны"),
    "sch_new": ("New loan", "Шинэ зээл"),
    "sch_paid": ("Payment", "Төлбөр"),
    "sch_interest": ("Interest", "Хүү"),
    "sch_principal": ("Principal", "Үндсэн зээл"),
    "sch_balance": ("Balance", "Үлдэгдэл"),
    "sch_sell_note": ("← the year you sell (year {n}). The schedule stops at the sale, month {m}. "
                      "The balance left then, {x}, is paid off from the sale.",
                      "← таны зарах жил ({n} дэх жил). Хуваарь зарах үед дуусна (нийт {m} сар). "
                      "Тэр үеийн зээлийн үлдэгдэл {x}-ийг зарсан мөнгөөр хаана."),
    "tab_cd": ("Closing costs", "Зээл олгохтой холбоотой зардал"),
    "cd_intro": ("Estimated closing costs, line by line, in the Closing Disclosure layout. "
                 "Most investment-property loans are business-purpose loans, so lenders give a "
                 "settlement statement instead of an official Closing Disclosure. Taxes and "
                 "recording fees follow the law. Lender, appraisal, title and settlement fees are "
                 "samples from two real closings (Illinois 2024, California 2026); type the fees "
                 "from your own Loan Estimate for your deal. The results above use these same lines.",
                 "Зээл олгохтой холбоотой зардлын тооцоо, мөр бүрээр, Closing Disclosure маягтын бүтцээр. "
                 "Хөрөнгө оруулалтын үл хөдлөх хөрөнгийн ихэнх зээл бизнесийн зориулалттай тул "
                 "зээлдүүлэгч албан ёсны Closing Disclosure биш, тооцоо нийлсэн хуудас өгдөг. "
                 "Татвар, бүртгэлийн хураамжийг хуулийн дагуу тооцов. Зээлдүүлэгчийн хураамж, "
                 "хөрөнгийн үнэлгээ, үл хөдлөх хөрөнгийн гэрчилгээний даатгал, хэлцэл баталгаажуулах шимтгэл нь хоёр бодит хэлцлийн жишээ "
                 "дүн (Иллинойс 2024, Калифорни 2026); өөрийн Loan Estimate дээрх хураамжийг "
                 "оруулна уу. Дээрх үр дүнг эдгээр мөрийн дүнгээр тооцсон."),
    "cd_location": ("City", "Хот"),
    "h_cd_location": ("Sets the city transfer tax and who pays which costs by local custom. "
                      "Not listed? Pick 'Other' - it uses the state and county taxes only; "
                      "your city may add its own.",
                      "Хотын transfer tax (өмчлөх эрх шилжихэд ногдох татвар) болон аль зардлыг хэн төлөх орон нутгийн "
                      "заншлыг тодорхойлно. Жагсаалтад байхгүй бол 'Бусад'-ыг сонгоно уу - зөвхөн "
                      "муж улс, тойргийн татварыг тооцно; таны хот нэмэлт татвартай байж болно."),
    "regz_estimate": ("Your actual rate, payment, and costs could be higher. Get an official "
                      "Loan Estimate before choosing a loan.",
                      "Таны бодит хүү, сарын төлбөр, зардал үүнээс өндөр байж болно. Зээл "
                      "сонгохоосоо өмнө албан ёсны Loan Estimate (Зээлийн урьдчилсан тооцоо) аваарай."),
    "cd_title_in": ("Title & settlement fees", "Үл хөдлөх хөрөнгийн гэрчилгээний даатгал, хэлцэл баталгаажуулах шимтгэл"),
    "cd_title_ph": ("sample estimate", "жишээ тооцоо"),
    "h_cd_title_in": ("Optional. If you have a Loan Estimate, type the total of its section C "
                      "(title insurance and settlement fees) here. It replaces our sample estimate. "
                      "It applies to your main loan: the purchase loan for Rental, the new loan at "
                      "the refinance for BRRR.",
                      "Заавал биш. Хэрэв танд Loan Estimate байгаа бол түүний C хэсгийн нийт дүнг "
                      "(үл хөдлөх хөрөнгийн гэрчилгээний даатгал, хэлцэл баталгаажуулах шимтгэл) "
                      "энд оруулна уу. Энэ нь манай жишээ тооцоог орлоно. Үүнийг таны үндсэн зээлд "
                      "тооцно: түрээсийн байрны хувьд худалдан авах зээл, АЗТД-ийн хувьд дахин "
                      "санхүүжилтийн шинэ зээл."),
    "cd_title_total": ("Title & settlement fees (your quote)",
                       "Үл хөдлөх хөрөнгийн гэрчилгээний даатгал, хэлцэл баталгаажуулах шимтгэл (таны авсан үнийн санал)"),
    "cd_sample": ("sample {x}", "жишээ {x}"),
    "cd_refi_date": ("Refinance closing date: {d} (the closing date plus the months to refinance).",
                     "Дахин санхүүжилтийн хэлцэл хаах огноо: {d} (хэлцэл хаах огноо дээр дахин "
                     "санхүүжүүлэх хүртэлх сарыг нэмсэн)."),
    "h_cd_close": ("The purchase closing date. It changes only the cash due at closing that is not a cost "
                   "(prepaid interest and the escrow deposit) and the tax proration. The closing costs "
                   "themselves do not depend on the date.",
                   "Худалдан авалтын хэлцэл хаах огноо. Энэ нь зөвхөн хэлцэл хаах үед төлөх, зардал биш "
                   "мөнгө (урьдчилан төлөх хүү, эскроу дансны анхны төлбөр) болон татварын хуваарилалтыг "
                   "өөрчилнө. Зээл олгохтой холбоотой зардал огнооноос хамаарахгүй."),
    "cd_loc_other": ("Other city", "Бусад хот"),
    "cd_commission_in": ("Agent commission %", "Агентын шимтгэл %"),
    "h_cd_commission": ("Total paid to both agents when you sell. National average about 5.5% "
                        "(2026); investors often negotiate 4%-5%.",
                        "Зарах үед хоёр агентад төлөх нийт шимтгэл. Улсын дундаж ойролцоогоор 5.5% "
                        "(2026); хөрөнгө оруулагчид ихэвчлэн 4%-5% болгож тохиролцдог."),
    "cd_close": ("Closing date", "Хэлцэл хаах огноо"),
    "cd_st_points": ("Short-term loan points %", "Богино хугацааны зээлийн шимтгэл %"),
    "h_cd_st_points": ("Hard-money lenders usually charge 1%-3% of the loan up front.",
                       "Богино хугацааны зээлдүүлэгчид ихэвчлэн зээлийн 1%-3%-ийг урьдчилан авдаг."),
    "cd_purchase": ("Purchase", "Худалдан авалт"),
    "cd_sum_title": ("Your closings at a glance", "Хэлцэл хаалтын товч дүн"),
    "cd_sum_closing": ("Closing", "Хэлцэл хаалт"),
    "cd_sum_costs": ("Closing costs", "Хэлцлийн зардал"),
    "cd_sum_cash": ("Prepaids and escrow (not a cost)", "Урьдчилж төлөх ба эскроу (зардал биш)"),
    "cd_sum_total": ("Paid at closing", "Хэлцэл хаах үед төлөх"),
    "cd_sum_total_row": ("Total", "Нийт"),
    "cd_cash_total": ("Also paid at closing, not a cost (F+G)",
                      "Хэлцэл хаах үед төлөх боловч зардал биш (F+G)"),
    "cd_sum_note": ("Closing costs are the fees you lose. Prepaids and escrow are your own money paid "
                    "ahead (insurance, interest, tax), so they are not a cost. Open a closing below "
                    "to see every line.",
                    "Хэлцлийн зардал нь буцаж ирэхгүй төлбөр. Урьдчилж төлөх ба эскроу нь таны "
                    "өөрийн мөнгөөр урьдчилан төлж буй даатгал, хүү, татвар тул зардал биш. Мөр "
                    "бүрийг харахын тулд доорх хэлцэл хаалтыг нээнэ үү."),
    # Cash at each closing (Dec 14, 2026). Mongolian is Claude's wording, for BDash to review.
    "ctc_heading": ("Cash at each closing", "Хэлцэл бүрийн бэлэн мөнгө"),
    "ctc_title_buy": ("Cash you bring to this closing", "Энэ хэлцэлд авчрах бэлэн мөнгө"),
    "ctc_title_refi": ("Cash at this closing", "Энэ хэлцлийн бэлэн мөнгө"),
    "ctc_title_sale": ("Cash you get from the sale", "Худалдаанаас авах бэлэн мөнгө"),
    "ctc_down": ("Price minus the loan (down payment)",
                 "Үнээс зээлийг хассан дүн (урьдчилгаа төлбөр)"),
    "ctc_costs": ("Closing costs", "Хэлцлийн зардал"),
    "ctc_prepaids": ("Prepaids and escrow", "Урьдчилж төлөх ба эскроу"),
    "ctc_prorate_credit": ("Property tax credit from the seller",
                           "Худалдагчаас тооцож өгөх үл хөдлөх хөрөнгийн татвар"),
    "ctc_prorate_pay": ("Property tax you repay the seller",
                        "Худалдагчид буцааж төлөх үл хөдлөх хөрөнгийн татвар"),
    "ctc_new_loan": ("New loan", "Шинэ зээл"),
    "ctc_payoff": ("Pay off the loan", "Зээлийн үлдэгдлийг хаах"),
    "ctc_sale_price": ("Sale price", "Худалдах үнэ"),
    "ctc_total_buy": ("Cash you bring", "Таны авчрах бэлэн мөнгө"),
    "ctc_total_bring": ("Cash you bring", "Таны авчрах бэлэн мөнгө"),
    "ctc_total_back": ("Cash back to you", "Танд буцаж ирэх мөнгө"),
    "ctc_total_sale": ("Cash you receive", "Таны авах бэлэн мөнгө"),
    "ctc_note": ("This is the money that changes hands on the closing day. Repairs are paid "
                 "after the closing, so they are not in these boxes. Your earnest money "
                 "deposit counts toward the down payment. Lender credits and seller credits "
                 "you negotiate would lower the cash you bring.",
                 "Энэ нь хэлцэл хаах өдөр шилжих мөнгө юм. Засварын зардлыг хэлцэл хаасны "
                 "дараа төлдөг тул энд ороогүй. Таны барьцаа мөнгө (earnest money) "
                 "урьдчилгаа төлбөрт тооцогдоно. Зээлдүүлэгч эсвэл худалдагчийн хөнгөлөлт "
                 "(credit) авбал таны авчрах мөнгө багасна."),
    "cd_lines": ("Line by line: {t}", "Мөр бүрээр: {t}"),
    "cd_purchase_st": ("Purchase with the short-term loan",
                       "Богино хугацааны зээлээр худалдан авах"),
    "cd_refi": ("Refinance (month {m})", "Дахин санхүүжилт ({m} {o} сар)"),
    "cd_sale": ("Sale (year {n}, seller's side)", "Худалдах ({n} {o} жил, худалдагчийн тал)"),
    "cd_sale_flip": ("Sale (month {n}, seller's side)", "Худалдах ({n} {o} сар, худалдагчийн тал)"),
    "cd_sec_A": ("A. Origination charges", "A. Зээл олголтын төлбөр"),
    "cd_sec_B": ("B. Services you cannot shop for", "B. Зээлдүүлэгчийн сонгосон үйлчилгээ"),
    "cd_sec_C": ("C. Services you can shop for", "C. Таны сонгож болох үйлчилгээ"),
    "cd_sec_E": ("E. Taxes and government fees", "E. Татвар, улсын хураамж"),
    "cd_sec_F": ("F. Prepaids", "F. Урьдчилан төлөх төлбөр"),
    "cd_sec_G": ("G. Initial escrow payment", "G. Эскроу дансны анхны төлбөр"),
    "cd_sec_H": ("H. Other", "H. Бусад"),
    "cd_points": ("Points ({x}% of the loan)", "Зээлийн шимтгэл (зээлийн {x}%)"),
    "cd_lender_fees": ("Lender fees (processing, underwriting)",
                       "Зээлдүүлэгчийн хураамж (баримт бүрдүүлэлт, зээлийн шинжилгээ)"),
    "cd_appraisal": ("Appraisal", "Хөрөнгийн үнэлгээ"),
    "cd_credit": ("Credit report", "Зээлийн мэдээллийн үйлчилгээ"),
    "cd_flood": ("Flood certificate", "Flood certificate (үерийн бүсийн тодорхойлолт)"),
    "cd_mers": ("MERS registration", "MERS (ипотекийн цахим бүртгэлийн систем)"),
    "cd_transcripts": ("Tax transcripts", "Татварын тайлангийн хуулбар"),
    "cd_taxservice": ("Tax service", "Татварын хяналтын үйлчилгээ"),
    "cd_title_lender": ("Title - lender's policy", "Үл хөдлөх хөрөнгийн гэрчилгээний даатгал - зээлдүүлэгчийн"),
    "cd_title_owner": ("Title - owner's policy", "Үл хөдлөх хөрөнгийн гэрчилгээний даатгал - өмчлөгчийн"),
    "cd_settlement": ("Title - settlement fee", "Хэлцэл баталгаажуулах шимтгэл"),
    "cd_title_other": ("Title - other fees (chain of title, CPL, endorsements, courier, wire)",
                       "Бусад хураамж (өмчлөлийн түүх, хамгаалалтын захидал, нэмэлт нөхцөл, "
                       "шуудан, гүйлгээ)"),
    "cd_escrow_fee": ("Escrow fee", "Эскроу үйлчилгээний хөлс"),
    "cd_notary": ("Notary", "Нотариатын үйлчилгээний хөлс"),
    "cd_courier": ("Courier", "Шуудан"),
    "cd_rec_service": ("Recording service", "Бүртгүүлэх үйлчилгээ"),
    "cd_attorney": ("Attorney", "Хуульч"),
    "cd_rec_deed": ("Recording fee - deed", "Улсын тэмдэгтийн хураамж (эд хөрөнгийн эрхийн улсын бүртгэл) - өмчлөх эрх"),
    "cd_rec_mortgage": ("Recording fee - mortgage", "Улсын тэмдэгтийн хураамж (эд хөрөнгийн эрхийн улсын бүртгэл) - ипотекийн гэрээ"),
    "cd_rec_release": ("Recording fee - mortgage release",
                       "Улсын тэмдэгтийн хураамж (эд хөрөнгийн эрхийн улсын бүртгэл) - ипотек дуусгавар болсон"),
    "cd_sb2": ("SB2 housing fee", "SB2 fee (Калифорнийн орон сууцны сангийн бүртгэлийн хураамж)"),
    "cd_tt_state": ("Transfer tax - state", "Transfer tax (өмчлөх эрх шилжихэд ногдох татвар) - муж улс"),
    "cd_tt_county": ("Transfer tax - county", "Transfer tax (өмчлөх эрх шилжихэд ногдох татвар) - тойрог (county)"),
    "cd_tt_city": ("Transfer tax - city", "Transfer tax (өмчлөх эрх шилжихэд ногдох татвар) - хот"),
    "cd_prepaid_ins": ("Homeowner's insurance (12 months)", "Орон сууцны даатгал (12 сар)"),
    "cd_prepaid_int": ("Prepaid interest ({x} a day for {n} days)",
                       "Урьдчилан төлөх хүү (өдөрт {x}, {n} өдөр)"),
    "cd_esc_ins": ("Escrow - insurance ({n} months x {x})", "Эскроу - даатгал ({n} сар x {x})"),
    "cd_esc_tax": ("Escrow - property tax ({n} months x {x})",
                   "Эскроу - үл хөдлөх эд хөрөнгийн албан татвар ({n} сар x {x})"),
    "cd_esc_adj": ("Aggregate adjustment", "Aggregate adjustment (эскроугийн нэгдсэн тооцооны залруулга)"),
    "cd_commission": ("Agent commission ({x}%)", "Агентын шимтгэл ({x}%)"),
    "cd_nhd": ("Natural hazard disclosure report", "Байгалийн аюулын мэдээллийн тайлан"),
    "cd_costs": ("Closing costs (A+B+C+E+H)", "Зээл олгохтой холбоотой зардал (A+B+C+E+H)"),
    "cd_sale_costs": ("Seller's closing costs", "Худалдагчийн хэлцлийн зардал"),
    "cd_app_uses": ("The results above still use {x} for these costs (a flat % estimate). The "
                    "next update switches the results to these line items.",
                    "Дээрх үр дүн эдгээр зардлыг одоогоор {x} (тогтмол хувиар тооцсон) гэж "
                    "тооцож байна. Дараагийн шинэчлэлээр үр дүнг эдгээр мөрийн дүнгээр тооцно."),
    "cd_app_uses_sale": ("The results above still use {x} (a flat % estimate). The next update "
                         "switches the results to these line items.",
                         "Дээрх үр дүн одоогоор {x} (тогтмол хувиар тооцсон) гэж тооцож байна. "
                         "Дараагийн шинэчлэлээр үр дүнг эдгээр мөрийн дүнгээр тооцно."),
    "cd_cash_items": ("Also paid at closing, not a cost (F+G): {x}",
                      "Хэлцэл хаах үед төлөх боловч зардал биш (F+G): {x}"),
    "cd_cash_items_note": ("Prepaids are the first year's insurance and interest up to the 1st "
                           "of next month; they are already in the cash flow. Escrow is your own "
                           "money the lender holds to pay future tax and insurance bills.",
                           "Урьдчилан төлөх төлбөр нь эхний жилийн даатгал болон дараа сарын 1-ний "
                           "хүртэлх хүү бөгөөд мөнгөн гүйлгээд аль хэдийн орсон. Эскроу нь ирээдүйн "
                           "татвар, даатгалын төлбөрт зээлдүүлэгчийн хадгалах таны өөрийн мөнгө."),
    "cd_escrow_note": ("Escrow uses the aggregate method with a 2-month cushion (RESPA, Reg X "
                       "12 CFR 1024.17).",
                       "Эскроуг нэгдсэн аргаар, 2 сарын нөөцтэйгээр тооцов (RESPA, Reg X "
                       "12 CFR 1024.17)."),
    "cd_prorate_credit": ("Tax proration: the seller credits you {x} for {a} to {b} (Illinois "
                          "taxes are paid a year late). A credit, not a cost.",
                          "Татварын хуваарилалт: худалдагч танд {a}-с {b} хүртэлх {x}-г тооцож "
                          "өгнө (Иллинойст татварыг жилийн дараа төлдөг). Энэ нь зардал биш, "
                          "буцаан олголт."),
    "cd_prorate_pay": ("Tax proration: you repay the seller {x} for {a} to {b} (California "
                       "taxes are paid ahead). Not a cost: it is your share of the tax.",
                       "Татварын хуваарилалт: та худалдагчид {a}-с {b} хүртэлх {x}-г буцааж "
                       "төлнө (Калифорнид татварыг урьдчилан төлдөг). Энэ нь зардал биш, таны "
                       "ногдох татвар."),
    "cd_sources": ("Sources: transfer taxes 35 ILCS 200/31-10, 55 ILCS 5/5-1031, City of Chicago "
                   "(7551), Cal. Rev. & Tax. Code 11911, Chicago Title city lists (2026); Cook County "
                   "Clerk recording fees; Cal. Gov. Code 27388.1 (SB2); escrow Reg X 12 CFR 1024.17. "
                   "Lender and title fee defaults come from two real closings: Illinois (Nov 2024) "
                   "and California (May 2026).",
                   "Эх сурвалж: transfer tax 35 ILCS 200/31-10, 55 ILCS 5/5-1031, Чикаго "
                   "хот (7551), Cal. Rev. & Tax. Code 11911, Chicago Title-ийн хотын жагсаалт (2026); "
                   "Cook County-ийн бүртгэлийн хураамж; Cal. Gov. Code 27388.1 (SB2); эскроу Reg X "
                   "12 CFR 1024.17. Зээлдүүлэгч болон үл хөдлөх хөрөнгийн гэрчилгээний даатгалын хураамжийн анхны дүн "
                   "нь хоёр бодит хэлцлээс: Иллинойс (2024 оны 11 сар), Калифорни (2026 оны 5 сар)."),
    "k_return_aco": ("Return test: the refi gives back all the cash you put in",
                    "Өгөөж зорилтод хүрсэн эсэх: дахин санхүүжилтээр оруулсан бүх мөнгөө буцааж авна"),
    "k_return": ("Return test: {x} a year. Your goal is {goal}%.",
                "Өгөөж зорилтод хүрсэн эсэх: жилд {x}. Таны зорилт {goal}%."),
    "k_repairs": ("Repairs test (yours, not the bank's): after saving for big repairs, "
                  "rent covers the loan {x}x",
                  "Засварын зардлыг даах эсэх (банкных биш, таных): томоохон засварт мөнгө "
                  "хуримтлуулсны дараа түрээс зээлийг {x}x нөхнө"),
    "k_repairs_low": (". Below 1.00x, you'd add your own money for big repairs.",
                      ". 1.00x-ээс доош бол томоохон засварт өөрийн мөнгө нэмнэ."),
    "f_mao_below": ("Most you should offer: **{mao}**, {x} below the asking price",
                    "Санал болгох дээд үнэ: **{mao}**, худалдагчийн зарах үнээс {x} бага"),
    "f_mao_under": ("Most you should offer: **{mao}**. The asking price is already {x} under it",
                    "Санал болгох дээд үнэ: **{mao}**. Худалдагчийн үнэ үүнээс {x} аль хэдийн бага"),
    "f_rent_bank": ("Rent the bank needs to see: **{x}**", "Банкны шаардах түрээс: **{x}**"),
    "f_rent_repairs": ("Rent to also cover big repairs: **{x}**",
                       "Томоохон засварын нөөцийг түрээсийн төлбөрт нэмсэн дүн: **{x}**"),
    "f_max_goal": ("Most you can pay to hit your {goal}% goal: **{x}**",
                   "{goal}% зорилтод хүрэх дээд үнэ: **{x}**"),
    "f_max_bank": ("Most you can pay to pass the bank test: **{x}**",
                   "Банкны шалгуурыг давах дээд үнэ: **{x}**"),
    "f_aco": ("Price where the refi gives back all your cash: **{x}**",
              "Дахин санхүүжилтээр бүх мөнгөө буцааж авах үнэ: **{x}**"),

# --- lender view ---
    "l_loan": ("Loan amount", "Зээлийн дүн"),
    "c_of_price": ("{x} of the price", "үнийн {x}"),
    "l_noi": ("Rent left after expenses", "Зардлын дараах түрээсийн орлого"),
    "c_noi": ("year 1, before the loan payment", "эхний жил, зээлийн төлбөрөөс өмнө"),
    "l_debt": ("Loan payments / yr", "Зээлийн төлбөр / жил"),
    "c_fixed": ("{x}% fixed, 30 years", "{x}% тогтмол хүү, 30 жил"),
    "c_apr": ("estimated APR {x}", "зээлийн бодит өртөг {x} (тооцоолсон)"),
    "c_bank_strong": ("rent {rent} ÷ PITIA {pitia}; minimum {m}x",
                      "түрээс {rent} ÷ сарын төлбөр {pitia}; доод харьцаа {m}x"),
    "note_rental": ("Your rent ÷ PITIA is {d}x and the loan is {ltv} of the price. "
                    "{s}x or more and a loan of 80% or less: a lender is likely to fund it. "
                    "{m}x or more: a lender may fund it with extra conditions. "
                    "Under {m}x: a lender won't fund it.",
                    "Таны түрээс / сарын төлбөрийн харьцаа {d}x, зээл үнийн {ltv}. "
                    "Харьцаа {s}x буюу түүнээс дээш, зээл үнийн 80 хувиас хэтрэхгүй бол банк "
                    "зээл олгох магадлал өндөр. Харьцаа {m}x буюу түүнээс дээш бол банк нэмэлт "
                    "шаардлага тавьж зээл олгож болзошгүй. Харьцаа {m}x хүрэхгүй бол банк зээл олгохгүй."),    "l_cap": ("Cap rate", "Капиталжуулалтын түвшин"),
    "c_cap": ("rent left after expenses ÷ price", "зардлын дараах түрээсийн орлого ÷ үнэ"),
    "p_cap": (
        "**Cap rate** shows what the property earns if you paid the full price in cash, "
        "with no loan: rent left after year-1 expenses **{noi}** ÷ price **{price}** "
        "= **{x}** a year.\n\n"
        "The loan is left out on purpose: every buyer's loan is different, but the "
        "property's cap rate is the same for everyone. Use it to compare properties in "
        "the same area: a higher cap rate means more income for the price.",
        "**Капиталжуулалтын түвшин** нь худалдагчийн зарах үнийг бүхэлд нь бэлнээр төлж, зээл аваагүй үед "
        "үл хөдлөх эд хөрөнгө жилд хэдэн хувийн орлого олохыг харуулна: эхний жилийн "
        "зардлын дараах түрээсийн орлого **{noi}** ÷ үнэ **{price}** = **{x}**.\n\n"
        "Хүн бүрийн зээл өөр байдаг тул зээлийг оруулаагүй. Ингэснээр ойролцоо "
        "байршилтай үл хөдлөх эд хөрөнгүүдийг хооронд нь харьцуулж болдог: хувь өндөр байх "
        "тусам үнэдээ харьцуулахад орлого их юм.",
    ),
    "l_new_loan": ("New loan", "Шинэ зээл"),
    "c_on_arv": ("on a value after repairs of {x}", "засварын дараах {x} үнэ цэнэд"),
    "l_refi_ltv": ("New loan % of value", "Зээл, байрны үнэлгээний харьцаа"),
    "c_refi_at": ("{type}, refinance at month {m}", "Дахин санхүүжилтээр ({type}), {m} {o} сард"),
    "l_cash_back": ("Cash back at refinance", "Дахин санхүүжилтээр гаргаж авсан бэлэн мөнгө"),
    "c_after_hm": ("after paying off the short-term loan",
                   "богино хугацааны зээлээ төлсний дараа"),
    "c_after_hm_costs": ("after paying off the short-term loan and {x} in refinance costs",
                         "богино хугацааны зээл болон дахин санхүүжилтийн {x} зардлыг "
                         "төлсний дараа"),
    "note_brrr": ("After the refinance, your rent ÷ PITIA is {d}x and the new loan is {ltv} "
                  "of the value. {s}x or more and a loan of 80% or less: a lender is likely to "
                  "fund it. {m}x or more: a lender may fund it with extra conditions. "
                  "Under {m}x: a lender won't fund it.",
                  "Дахин санхүүжилтийн дараа таны түрээс / сарын төлбөрийн харьцаа {d}x, "
                  "шинэ зээл үнэлгээний {ltv}. Харьцаа {s}x буюу түүнээс дээш, зээл үнэлгээний "
                  "80 хувиас хэтрэхгүй бол банк зээл олгох магадлал өндөр. Харьцаа {m}x буюу "
                  "түүнээс дээш бол банк нэмэлт шаардлага тавьж зээл олгож болзошгүй. Харьцаа "
                  "{m}x хүрэхгүй бол банк зээл олгохгүй."),
    "l_hm_loan": ("Short-term loan", "Богино хугацааны зээл"),
    "c_pct_price": ("{x}% of the price", "үнийн {x}%"),
    "l_ltv_arv": ("Loan % of sale price", "Зээл, зарах үнийн %"),
    "c_cap75": ("lenders cap this at 75%", "зээлдүүлэгчид үүнийг 75%-иар хязгаарладаг"),
    "l_ltc": ("Loan % of total cost", "Зээл, нийт зардлын %"),
    "c_ltc": ("loan ÷ (price + repairs)", "зээл ÷ (үнэ + засвар)"),
    "l_time": ("Time to sell", "Зарах хугацаа"),
    "v_months": ("{n} months", "{n} сар"),
    "c_buy_sell": ("from buying to selling", "худалдаж авснаас зарах хүртэл"),
    "note_flip_ok": ("The loan is {x} of the sale price, under the 75% cap. "
                     "A short-term lender is likely to fund.",
                     "Зээл зарах үнийн дүнгийн {x}-ийг эзэлж байгаа нь зээлдүүлэгчийн 75%-ийн шалгуураас бага байна. "),
    "note_flip_bad": ("The loan is {x} of the sale price, over the 75% cap. "
                      "Expect the lender to lower the loan or say no.",
                      "Зээл зарах үнийн дүнгийн {x}-ийг эзэлж байгаа нь зээлдүүлэгчийн 75%-ийн шалгуураас их байна. "
                      "Зээлийн хэмжээг бууруулах эсвэл зээл олгохгүй байж болзошгүй."),
    "fund": ("Will a lender fund it?", "Банк зээл олгох уу?"),
    "a_STRONG": ("STRONG", "Шаардлагыг бүрэн хангасан"),
    "a_LIKELY": ("LIKELY", "Зээл олгох магадлал өндөр"),
    "a_CONDITIONAL": ("CONDITIONAL", "Нэмэлт шаардлагатайгаар олгож болзошгүй"),
    "a_LIKELY DECLINE": ("LIKELY DECLINE", "Зээл олгохгүй байх магадлал өндөр"),
    "a_DECLINE": ("DECLINE", "Зээл олгохгүй"),

    "a_MEETS MIN": ("MEETS THE LENDER'S MINIMUM", "Банкны доод шаардлагыг хангаж байна"),
    "a_LTV HIGH": ("LOAN TOO HIGH", "Зээлийн хэмжээ хэт өндөр"),
    "a_BELOW MIN": ("BELOW THE LENDER'S MINIMUM", "Банкны доод шаардлагыг хангахгүй байна"),
    "b_price": ("price", "үнийн"),
    "b_value": ("value after repairs", "засварын дараах үнэлгээний"),
    "after_refi": (" These figures are after the refinance.", " Энэ тооцоо дахин санхүүжилтийн дараах байдлаар."),
    "n_meets": ("Rent ÷ PITIA is {d}x and your lender's minimum is {m}x. The loan is {ltv} "
                "of the {base}, within the usual 80% limit. Rent could fall to {need} "
                "a month and still meet the minimum.",
                "Түрээс / сарын төлбөрийн харьцаа {d}x, банкны шаардах доод харьцаа {m}x. "
                "Зээл {base} {ltv} буюу ихэвчлэн тавигддаг 80 хувийн хязгаараас хэтрээгүй. "
                "Сарын түрээс {need} хүртэл буурсан ч банкны доод шаардлагыг хангана."),
    "n_ltv": ("Rent ÷ PITIA is {d}x, which meets your lender's minimum of {m}x, but the loan "
              "is {ltv} of the {base}. Most DSCR lenders lend up to 80%.",
              "Түрээс / сарын төлбөрийн харьцаа {d}x, банкны шаардах доод харьцаа {m}x тул "
              "хангаж байна. Гэвч зээл {base} {ltv} байна. Ихэнх банк 80 хувиас хэтрэхгүй "
              "зээл олгодог."),
    "n_below": ("Rent ÷ PITIA is {d}x and your lender's minimum is {m}x. Rent would need to "
                "be {need} a month to reach it.",
                "Түрээс / сарын төлбөрийн харьцаа {d}x, банкны шаардах доод харьцаа {m}x. "
                "Үүнд хүрэхийн тулд сарын түрээс {need} байх шаардлагатай."),
    # --- sensitivity ---
    "var_Purchase price": ("Purchase price", "Худалдан авах үнэ"),
    "var_Value after repairs": ("Value after repairs", "Засварын дараах үнэ цэнэ"),
    "var_Repair budget": ("Repair budget", "Засварын төсөв"),
    "var_Monthly rent": ("Monthly rent", "Сарын түрээс"),
    "var_New loan rate": ("New loan rate", "Шинэ зээлийн хүү"),
    "var_New loan % of value": ("New loan % of value", "Зээл, байрны үнэлгээний харьцаа"),
    "var_Home value growth": ("Home value growth", "Байрны үнийн өсөлт"),
    "var_Loan rate": ("Loan rate", "Зээлийн хүү"),
    "var_Empty months": ("Empty months", "Түрээслэгчгүй байх хугацаа"),
    "var_Rent increases": ("Rent increases", "Түрээсийн өсөлт"),
    "s_driver": ("**Biggest driver: {name}.** Within the changes tested below, your yearly "
                 "return ranges from **{lo}** to **{hi}** (your deal: {base}).",
                 "**Хамгийн их нөлөөлөх хүчин зүйл: {name}.** Доорх өөрчлөлтүүдийн хүрээнд "
                 "таны жилийн өгөөж **{lo}**-иас **{hi}** хүртэл байна (таны тооцоо: {base})."),
    "s_helps": ("Helps your return", "Өгөөжийг нэмэгдүүлнэ"),
    "s_hurts": ("Hurts your return", "Өгөөжийг бууруулна"),
    "s_lower": ("lower", "бага"),
    "s_higher": ("higher", "өндөр"),
    "s_hover": ("%{customdata[2]}: %{customdata[1]}<br>Yearly return: %{customdata[0]:.2%}<extra></extra>",
                "%{customdata[2]}: %{customdata[1]}<br>Жилийн өгөөж: %{customdata[0]:.2%}<extra></extra>"),
    "s_title": ("What moves your yearly return most<br><sup>Dotted line = your deal, {base}</sup>",
                "Жилийн өгөөжид юу хамгийн их нөлөөлөх вэ?<br><sup>Тасархай шугам = Таны хөрөнгө оруулалтын өгөөж, {base}</sup>"),
    "s_line": ("Your deal {base}", "Таны өгөөж {base}"),
    "s_flip_info": ("These charts are for rentals. A flip is judged on its profit, so check the "
                    "profit tests and Most you should offer in the Investor view.",
                    "Эдгээр график түрээсийн байранд зориулагдсан. Засаад зарах хөрөнгө оруулалтыг "
                    "ашгаар нь үнэлдэг тул Хөрөнгө оруулагчийн хувьд хэсгийн ашгийн шалгуур болон "
                    "санал болгох дээд үнийг харна уу."),
    "s_brrr_aco_info": ("This deal gives back all the cash you put in at the refinance, so there's "
                        "no yearly return to compare. Lower the value after repairs or the new "
                        "loan % to see this chart.",
                        "Дахин санхүүжилтээр оруулсан бүх мөнгөө буцааж авах тул харьцуулах жилийн "
                        "өгөөж байхгүй. Графикийг харахын тулд засварын дараах үнэ цэнэ эсвэл "
                        "зээл, байрны үнэлгээний харьцааг бууруулна уу."),
    "s_cap_brrr": ("Blue bars help your return, grey bars hurt it. Each bar changes one input up "
                   "or down, with everything else the same. Changes tested: value after repairs, "
                   "rent and price ±10%; repairs ±25%; new loan % ±5%; new loan rate ±1%.",
                   "Хэрхэн унших вэ: хэвтээ тэнхлэгт жилийн өгөөжийг, босоо тэнхлэгт өгөөжид "
                   "нөлөөлөх хүчин зүйлүүдийг харуулав. Багана бүр тухайн хүчин зүйлийн өсөлт, "
                   "бууралт нь хөрөнгө оруулалтын өгөөжид хэрхэн нөлөөлөхийг харуулна. Цэнхэр өнгөтэй "
                   "багана нь өгөөжид эерэгээр, саарал өнгөтэй багана нь сөргөөр нөлөөлөх өөрчлөлт. "
                   "Голд байгаа тасархай шугам нь таны оруулсан тоогоор гарсан хөрөнгө оруулалтын "
                   "өгөөж. Хүчин зүйл бүрийг дараах хэмжээгээр өсгөж, бууруулж тооцов: засварын дараах үнэ цэнэ, "
                   "түрээс ±10%; засварын төсөв ±25%; зээл, байрны үнэлгээний харьцаа ±5 нэгж хувь; шинэ зээлийн хүү ±1 нэгж хувь."),
    "s_aco_star": (" * At that change you'd get all your cash back at the refinance, so that bar "
                   "isn't comparable.",
                   " * Энэ өөрчлөлтөөр дахин санхүүжилтээр бүх мөнгөө буцааж авах тул тухайн "
                   "баганыг харьцуулах боломжгүй."),
    "s_cap_rental": ("Blue bars help your return, grey bars hurt it. Each bar changes one input up "
                     "or down, with everything else the same. Changes tested: price and rent ±10%; "
                     "loan rate and rent increases ±1%; empty months ±3%; home value growth ±1.5%.",
                     "Хэрхэн унших вэ: хэвтээ тэнхлэгт жилийн өгөөжийг, босоо тэнхлэгт өгөөжид "
                     "нөлөөлөх хүчин зүйлүүдийг харуулав. Багана бүр тухайн хүчин зүйлийн өсөлт, "
                     "бууралт нь хөрөнгө оруулалтын өгөөжид хэрхэн нөлөөлөхийг харуулна. Цэнхэр өнгөтэй "
                     "багана нь өгөөжид эерэгээр, саарал өнгөтэй багана нь сөргөөр нөлөөлөх өөрчлөлт. "
                     "Голд байгаа тасархай шугам нь таны оруулсан тоогоор гарсан хөрөнгө оруулалтын "
                     "өгөөж. Хүчин зүйл бүрийг дараах хэмжээгээр өсгөж, бууруулж тооцов: үнэ, түрээс "
                     "±10%; зээлийн хүү, түрээсийн өсөлт ±1 нэгж хувь; түрээслэгчгүй хугацаа ±3 нэгж "
                     "хувь; байрны үнийн өсөлт ±1.5 нэгж хувь."),
    "s_after_points": (" ({x}% after points)", " (оноо авсны дараа {x}%)"),
    "s_reach": ("**At your {rate} rate, you reach your {goal}% goal if you pay {price} or less.**",
                "**{rate} хүүтэй үед {price} буюу түүнээс бага төлбөл {goal}% зорилтдоо хүрнэ.**"),
    "s_no_price": ("**No price in this range reaches your {goal}% goal at this rate.**",
                   "**Энэ хүүгээр энэ хүрээний аль ч үнээр {goal}% зорилтод хүрэхгүй.**"),
    "s_heat_hover": ("Loan rate %{y}<br>Price %{x}<br>Yearly return %{z:.2%}<extra></extra>",
                     "Зээлийн хүү %{y}<br>Үнэ %{x}<br>Жилийн өгөөж %{z:.2%}<extra></extra>"),
    "s_return_short": ("Return", "Өгөөж"),
    "s_heat_title": ("Yearly return by price and loan rate (grey = your {goal}% goal)",
                     "Үнэ болон зээлийн хүүгээр жилийн өгөөж (саарал = таны {goal}% зорилт)"),
    "s_loan_rate": ("Loan rate", "Зээлийн хүү"),
    "s_heat_cap": ("How to read this: each cell is your yearly return if you paid that price "
                   "(across) at that loan rate (down). Blue beats your goal, red misses it. "
                   "The middle cell is your deal as entered.",
                   "Хэрхэн унших вэ: хэвтээ тэнхлэгт худалдан авах үнэ, "
                   "босоо тэнхлэгт зээлийн хүүг харуулав. Нүд бүрт худалдан авах үнэ болон "
                   "хүүгийн өөрчлөлтөөр гарах жилийн өгөөжийг харуулна. Цэнхэр өнгөтэй "
                   "нүдэнд өгөөж таны зорилтоос давсан, улаан өнгөтэй нүдэнд зорилтод хүрээгүй. "
                   "Голд байгаа нүд нь таны оруулсан үнэ, хүүгээр гарсан өгөөж."),

    # --- cash flow table ---
    "cf_amount": ("Amount", "Дүн"),
    "cf_price": ("Purchase price", "Худалдан авах үнэ"),
    "cf_repairs": ("Repairs", "Засвар"),
    "cf_hm_interest": ("Short-term loan interest", "Богино хугацааны зээлийн хүү"),
    "cf_hm_fee": ("Short-term lender fee", "Богино хугацааны зээлдүүлэгчийн шимтгэл"),
    "cf_closing": ("Buying closing costs", "Зээл олгохтой холбоотой зардал"),
    "cf_holding": ("Holding costs ({n} months)", "Эзэмших зардал ({n} сар)"),
    "cf_selling": ("Selling costs", "Борлуулалтын зардал"),
    "cf_total": ("Total cost", "Нийт зардал"),
    "cf_sale": ("Sale price", "Зарах үнэ"),
    "cf_cash_in": ("Cash you put in", "Оруулсан бэлэн мөнгө"),
    "cf_cap_flip": ("A flip is one buy and one sale, so this lists the money in the order it "
                    "moves rather than year by year. Selling costs and the loan payoff are paid "
                    "out of the sale money at closing.",
                    "Засаад зарах нь нэг удаа авч, нэг удаа зарах тул жилээр биш, мөнгө шилжих "
                    "дарааллаар жагсаасан. Борлуулалтын зардал болон зээлийн үлдэгдлийг хэлцэл "
                    "хаах үед борлуулалтын мөнгөнөөс төлнө."),
    "cf_year": ("Year {n}", "{n} {o} жил"),
    "cf_year_short": ("Y{n}", "{n} {o} жил"),
    "cf_gross_rent": ("Rent charged", "Түрээсийн орлого"),
    "cf_effective_income": ("Rent after empty months", "Түрээслэгчгүй хугацааны дараах түрээс"),
    "cf_operating_expenses": ("Running costs", "Үйл ажиллагааны зардал"),
    "cf_noi": ("Rent left after expenses", "Зардлын дараах түрээсийн орлого"),
    "cf_interest": ("Loan interest", "Хүүгийн төлбөр"),
    "cf_debt_service": ("Loan payments", "Зээлийн төлбөр"),
    "cf_capex_reserve": ("Saved for big repairs", "Засварт зориулсан нөөц"),
    "cf_cash_flow": ("Cash flow", "Мөнгөн гүйлгээ"),
    "cf_principal": ("Loan paid down (yours at sale)", "Төлөгдсөн үндсэн зээл (зарахад таных)"),
    "cf_cash_out_at_refi": ("Cash back at refinance", "Дахин санхүүжилтээр гаргаж авсан бэлэн мөнгө"),
    "cf_sale_proceeds": ("Cash from sale", "Борлуулалтаас орох мөнгө"),
    "cf_cap_brrr_wait": ("Months 1 to {r}: the property is empty for repairs, so there is no rent. "
                         "You pay interest on the short-term loan plus property tax, insurance and "
                         "HOA. From month {r1}, rent starts and you keep paying the short-term loan "
                         "interest until the refinance in month {m}. Then the new 30-year loan's "
                         "payments start. Cash flow is rent left after expenses, minus loan "
                         "payments and money saved for big repairs.",
                         "1-{r} {or_} сар: засварын хугацаанд түрээслэгчгүй тул түрээсийн орлого "
                         "байхгүй. Богино хугацааны зээлийн хүү, үл хөдлөх эд хөрөнгийн албан "
                         "татвар, даатгал, СӨХ төлбөрийг төлнө. {r1} {or1} сараас түрээс орж "
                         "эхэлнэ. {m} {o} сард дахин санхүүжилт хийх хүртэл богино хугацааны "
                         "зээлийн хүүг төлсөөр байна, дараа нь шинэ 30 жилийн зээлийн төлбөр "
                         "эхэлнэ. Мөнгөн гүйлгээ = зардлын дараах түрээсийн орлого - зээлийн "
                         "төлбөр - засварт зориулсан нөөцийн зардал."),
    "cf_cap_brrr": ("Months 1 to {m}: the property is empty for repairs, so there is no rent. You "
                    "pay interest on the short-term loan plus property tax, insurance and HOA. After "
                    "the refinance, rent starts and the new 30-year loan's payments start. Cash flow "
                    "is rent left after expenses, minus loan payments and money saved for big repairs.",
                    "1-{m} {o} сар: засварын хугацаанд түрээслэгчгүй тул түрээсийн орлого байхгүй. "
                    "Богино хугацааны зээлийн хүү, үл хөдлөх эд хөрөнгийн албан татвар, даатгал, "
                    "СӨХ төлбөрийг төлнө. Дахин санхүүжилтийн дараа түрээс орж, шинэ 30 жилийн "
                    "зээлийн төлбөр эхэлнэ. Мөнгөн гүйлгээ = зардлын дараах түрээсийн орлого - "
                    "зээлийн төлбөр - засварт зориулсан нөөцийн зардал."),
    "cf_dscr_by_year": ("DSCR (rent ÷ PITIA), by year: {x}",
                        "Түрээс / сарын төлбөрийн харьцаа, жилээр: {x}"),
    "cf_cap_rental": ("Cash flow is rent left after expenses, minus the full loan payment "
                      "(interest and principal) and money saved for big repairs. The principal you "
                      "pay down comes back to you when you sell, as a smaller loan balance in the "
                      "cash from sale.",
                      "Мөнгөн гүйлгээ = зардлын дараах түрээсийн орлого - зээлийн төлбөр (хүү ба "
                      "үндсэн зээл) - засварт зориулсан нөөцийн зардал. Төлсөн үндсэн зээл тань "
                      "зарах үед зээлийн үлдэгдэл бага байх хэлбэрээр борлуулалтаас орох мөнгөнд "
                      "буцаж ирнэ."),

    # --- footer ---
    "disclaimer": ("For education and deal screening only. Not financial, lending, tax or "
                   "investment advice. Check every number with your own lender and advisors.",
                   "Зөвхөн сургалт болон анхан шатны үнэлгээнд зориулав. Санхүү, зээл, татвар, "
                   "хөрөнгө оруулалтын зөвлөгөө биш. Тоо бүрийг өөрийн зээлдүүлэгч, "
                   "зөвлөхүүдтэйгээ нягтална уу."),

}


def tr(lang):
    """Return a lookup function for the chosen language."""
    i = 0 if lang == "en" else 1

    def T(key, default=None, **kw):
        if key in TEXT:
            s = TEXT[key][i]
        else:
            s = key if default is None else default
        return s.format(**kw) if kw else s

    return T

def mn_ord(n):
    """Mongolian ordinal ending: 1 дэх, 2 дахь, 4 дэх, 9 дэх..."""
    n = int(n)
    d = n % 10
    if d:
        return "дэх" if d in (1, 4, 9) else "дахь"
    t = (n // 10) % 10
    if t:
        return "дэх" if t in (4, 9) else "дахь"
    return "дахь"