
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command

TOKEN = "8269266693:AAHiYLgEhlQlFfyczjObCvHlAlqx-t7hZhU"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Kimyo ma'lumotlar bazasi (UZBEKCHA)
chem_data = {
    "kalsiy karbonat": "CaCO3",
    "suv": "H2O",
    "natriy xlorid": "NaCl",
    "uglerod dioksid": "CO2",
    "kaliy permanganat": "KMnO4",
    "ammiak": "NH3",
    "oltingugurt kislotasi": "H2SO4",
    "azot kislotasi": "HNO3",
    "fosfor kislotasi": "H3PO4",
    "glyukoza": "C6H12O6",
    "vodorod sulfid":"H2S",
    "vodorod bromid": "HBr",
    "vodorod yodid": "HI",
    "vodorod ftorid": "HF",
    "metasilikat kislota": "H2SiO3",
    "oltingugurt(iv) kislotasi": "H2SO3",
    "xlorat kislota": "HClO3",
    "perxlorat kislota": "HClO4",
    "natriy sulfat": "Na2SO4",
    "kaliy karbonat": "K2CO3",
    "magniy xlorid": "MgCl2",
    "kaltsiy xlorid": "CaCl2",
    "bariy xlorid": "BaCl2",
    "alyuminiy xlorid": "AlCl3",
    "temir(ii) sulfat": "FeSO4",
    "temir(iii) sulfat": "Fe2(SO4)3",
    "mis(ii) xlorid": "CuCl2",
    "rux sulfat": "ZnSO4",
    "qo‘rg‘oshin(ii) nitrat": "Pb(NO3)2",
    "kumush nitrat": "AgNO3",
    "natriy fosfat": "Na3PO4",
    "ammoniy sulfat": "(NH4)2SO4",
    "ammoniy nitrat": "NH4NO3",
    "natriy gidrokarbonat": "NaHCO3",
    "kaliy gidrosulfat": "KHSO4",
    "kaltsiy gidrokarbonat": "Ca(HCO3)2",
    "magniy gidrokarbonat": "Mg(HCO3)2",
    "natriy silikat": "Na2SiO3",
    "kaliy silikat": "K2SiO3",
    "alyuminiy sulfat": "Al2(SO4)3",
    "xrom(iii) oksid": "Cr2O3",
    "marganes(iv) oksid": "MnO2",
    "nikel(ii) xlorid": "NiCl2",
    "kobalt(ii) xlorid": "CoCl2",
    "natriy sulfid": "Na2S",
    "kaltsiy sulfid": "CaS",
    "kaliy sulfid": "K2S",
    "mis(ii) oksid": "CuO",
    "mis(i) oksid": "Cu2O",
    "qo‘rg‘oshin(iv) oksid": "PbO2",
    "qo‘rg‘oshin(ii) oksid": "PbO",
    "qalay(ii) xlorid": "SnCl2",
    "qalay(iv) xlorid": "SnCl4",
    "natriy bromid": "NaBr",
    "kaliy bromid": "KBr",
    "kaltsiy bromid": "CaBr2",
    "rux xlorid": "ZnCl2",
    "natriy yodid": "NaI",
    "kaliy yodid": "KI",
    "kaltsiy yodid": "CaI2"



}

# Teskari tarjima qilish (formula → nom)
reverse_chem = {v.lower(): k for k, v in chem_data.items()}

@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer(
        "👋 Assalomu alaykum!\n"
        "Kimyoviy moddalarning **nomi** yoki **formulasini** yuboring.\n"
        "Men sizga tarjima qilib beraman.\n\n"
        "Masalan:\n"
        "➡️ *suv*\n"
        "➡️ *H2O*",
        parse_mode=ParseMode.MARKDOWN
    )

@dp.message()
async def translate(msg: types.Message):
    text = msg.text.lower().replace(" ", "")

    # 1) Nom → Formula
    for name, formula in chem_data.items():
        if msg.text.lower() == name:
            await msg.answer(f"🔍 Topildi:\n**{name} → {formula}**", parse_mode=ParseMode.MARKDOWN)
            return

    # 2) Formula → Nom
    if text in reverse_chem:
        name = reverse_chem[text]
        await msg.answer(f"🔍 Topildi:\n**{text.upper()} → {name}**", parse_mode=ParseMode.MARKDOWN)
        return

    # Hech narsa topilmasa
    await msg.answer("❗ Kechirasiz, ma'lumot topilmadi.\n"
                     "Iltimos boshqa nom yoki formulani kiriting.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
