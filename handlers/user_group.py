from aiogram import types,Router,F
from aiogram.filters import CommandStart,Command
bad_words=["67",'антон чигур','я опаздываю','Gazan','мизулина','шаман','лизать байкал']
group_router=Router()

@group_router.message(F.text)
async  def cleaner(message:types.Message):
    message_lst=message.text.split(" ")
    for word in message_lst:
        if word in bad_words:
            await  message.answer(f"{message.from_user.first_name} ты очень нехороший человек ты не попадешь в мир  роблокса")
            await message.delete()


