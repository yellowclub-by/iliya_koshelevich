from email import message

from aiogram import types,Router,F
from aiogram.filters import CommandStart,Command
from Keyboards import reply
user_router=Router()

@user_router.message(F.text.lower()=='200')
async def echo(message:types.Message):
    await message.answer('жених приехал')




@user_router.message(F.text.lower() == 'кайф для ушей')
async  def command_start(message:types.Message):
    await message.answer('https://www.tiktok.com/@imaharayannie/video/7631695527721143570?q=%D1%82%D0%B5%D1%82%D0%B5%D0%BD%D1%8C%D0%BA%D0%B8%20%D0%BD%D0%B0%20%D1%84%D0%B8%D1%82%D0%BD%D0%B5%D1%81%D0%B5%20%D0%BF%D0%BE%D0%B4%20%20%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%20%D0%BF%D0%B5%D1%81%D0%B8%D0%BA%D0%BE%D0%B2%20&t=1777386549765"')

@user_router.message(F.text.lower() == 'о нас')
@user_router.message(Command('about'))
async  def about(message:types.Message):
    await message.answer("🚀 Ваш личный ассистент в Telegram!\nИспользуйте нашего бота для [основной функции/развлечения/услуги], и забудьте о скуке и хлопотах.\nБыстро, удобно и всегда на связи!🔥\nФункции бота:\n[Краткое описание ключевой функции 1]\n[Краткое описание ключевой функции 2]\n[Краткое описание ключевой функции 3]\nПрисоединяйтесь и получайте максимум удовольствия и пользы! 🎯")


@user_router.message(Command('catalog'))
async  def catalog(message:types.Message):
    await message.answer('Anton Chigurh празднует в китае нг\nAnton Chigurh празднует китайский нг\nAnton Chigurh празднует в китае 8 марта\nAnton Chigurh празднует в китае праздник фонарей в китае\nAnton Chigurh празднует в китае день посадки деревьев\n Anton Chigurh празднует в китае праздник чистотыи ясности Цин Мин\nAnton Chigurh празднует в китае Фестиваль воздушных змеев в Китае\n  Anton Chigurh празднует в китае праздник День труда в Китае\n多寫點你自己的東西吧，我受夠了這一切，中共找不到我。',reply_markup=reply.main_kb)

@user_router.message(F.text.lower() == '1')
async def Bob(message:types.Message):
    await message.answer('Во время праздника в него попал дрон(((')

@user_router.message(F.text.lower() == '2')
async def Ben(message:types.Message):
    await message.answer('все было хорошо)))')

@user_router.message(F.text.lower() == '3')
async def Bro(message:types.Message):
    await message.answer('Во время праздника Партия захотела удалить файлы Эйпштейна а Антон Чигур спасал дядюшку Эйпштейна от китайской Партии')

@user_router.message(F.text.lower() == '4')
async def Alex(message:types.Message):
    await message.answer('Во время праздника приехали ТЦК и хотели забрать нашего Чигура но дядя Эйпштейн натравил на них своих детей с острова.В итоге была кровапролитная битва для ТЦК(((')

@user_router.message(F.text.lower() == '5')
async def Xela(message:types.Message):
    await message.answer('Во время праздника приехал Эммерсон Дамбудзо Мнангагва и пил с Чигуром за его здоровье а потом они поехали в Зимбабве и бегали за Вупсенем и Пупсенем')

@user_router.message(F.text.lower() == '6')
async def Orb(message:types.Message):
    await message.answer('Во время праздника случилась трагедия  злой Зелебражник украл у  Дурова Павла Валерьевича всех его детей а Антон Чигур со своей супер-геройской командой отбивались от зараженных акумой детей.В итоге ЗелеБражник проиграл. ')

@user_router.message(F.text.lower() == '7')
async def Neb(message:types.Message):
    await message.answer('https://www.tiktok.com/@bsweedyone/video/7627175724046109974?is_from_webapp=1&sender_device=pc')

#@user_router.message(F.text)
#@user_router.message(F.text.lower)=='ok'
#@user_router.message(F.text.lower().contains("носики"))
#async  def tetenki_na_fitnese(message:types.Message):
 #   await message.answer('тетеньки на фитнесе')



