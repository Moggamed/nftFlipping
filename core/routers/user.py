from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandObject, CommandStart
from aiogram import Bot, Dispatcher, Router, F
from aiogram.fsm.context import FSMContext

from core.classes.monitor_manager import MonitorManager
from core.classes.mailing_manager import MailingManager

from core.keyboards.gifts_kb import generate_kb_list_for_monitoring, generate_kb_for_gift
from core.keyboards.user_kb import back_kb, confirm_buy_kb

from core.db.collections_info import update_collections_users
from core.db.user_gifts import add_user_gift, get_user_gifts

from core.modules.get_collection_stats import volume_to_text

from config import temp_dict_of_nft_data, admin_id


monitor_manager = MonitorManager()
mailing_manager = MailingManager()
router = Router()

@router.message(F.text == '/start')
async def msg(message: Message):
    # await message.answer(f'Мониторинг запущен')
    # await monitor_manager.start(message.bot, message.from_user.id)
    await message.bot.send_message(admin_id, f'{message.from_user.username} запустил бота')

@router.message(F.text == '/stop')
async def stop_monitor_command(message: Message):
    await message.answer('Мониторинг остановлен')
    await monitor_manager.stop()


@router.callback_query(F.data == 'restart_monitoring_button')
async def restart_monitoring_button_pressed(callback: CallbackQuery):
    await callback.message.answer(f'Мониторинг перезапущен')
    await monitor_manager.start(callback.bot, callback.from_user.id)










@router.callback_query(F.data.startswith('turn='))
async def turn_collection(callback: CallbackQuery):
    collection = callback.data.split('=')[1]
    update_collections_users(collection, callback.from_user.id)
    await callback.message.edit_reply_markup('Вот список доступных коллекций:',
                         reply_markup=generate_kb_list_for_monitoring(callback.from_user.id))
    

@router.message(F.text == '/stats')
async def get_stats(message: Message):
    text = await volume_to_text(15)
    await message.answer(text, reply_markup=back_kb(),
                         parse_mode='HTML', link_preview_options={'is_disabled': True})
    

@router.message(F.text == '/gifts')
async def user_gifts_pressed(message: Message):
    gifts = get_user_gifts(message.from_user.id)
    text = f'⌜‾‾‾‾‾СПИСОК ВАШИХ ПОДАРКОВ‾‾‾‾‾⌝\n'
    for gift in gifts:
        print(gift)
        text += f'<a href="{gift[3]}">{gift[2]}</a> <b>#{gift[4]} - {gift[5]}⛛</b>\n'
    await message.answer(text,
                         reply_markup=None,
                         parse_mode='HTML')


@router.message(F.text == '/mailing')
async def mailing_process(message: Message):
    text = message.text
    started = await mailing_manager.start(6816444303, text, 1)

    if started:
        await message.answer("✅ Рассылка запущена")
    else:
        await message.answer("⚠️ Рассылка уже выполняется")







@router.callback_query(F.data.startswith('back_'))
async def back_button_pressed(callback: CallbackQuery):
    global temp_dict_of_nft_data
    data = callback.data.split('_')[1:]
    path = data[0]
    if path == 'main':
        await callback.message.edit_text('Вы вернулись в главное меню',
                                      reply_markup=None)
    elif path == 'gift':
        nft_data = temp_dict_of_nft_data[int(data[1])]
        text = nft_data['text']
        await callback.message.edit_text(text, 
                                         reply_markup=generate_kb_for_gift(nft_data['url'], data[1]),
                                         parse_mode='HTML')








@router.callback_query(F.data.startswith('buy='))
async def buy_nft_pressed(callback: CallbackQuery):
    global temp_dict_of_nft_data
    dct_id = int(callback.data.split('=')[1])
    await callback.message.edit_reply_markup(reply_markup=confirm_buy_kb(dct_id))



@router.callback_query(F.data.startswith('confirm_buy='))
async def confirm_buy_pressed(callback: CallbackQuery):
    global temp_dict_of_nft_data
    
    dct_id = callback.data.split('=')[1]
    data = None
    try:
        data = temp_dict_of_nft_data[int(dct_id)]
    except KeyError:
        await callback.message.edit_text('Покупка возможна только при запущенном мониторинге :(',
                                         reply_markup=back_kb())
    if data:
        url = data['url']
        add_user_gift(callback.from_user.id, data['id'], data['name'],
                  url, data['tg_id'], data['price'])
        await callback.message.edit_text(f'Вы успешно купили <a href="{url}">NFT</a>',
                                         reply_markup=back_kb(),
                                         parse_mode='HTML')













# @router.message(F.text)
# async def s(message: Message):
#     await message.answer('Вот список доступных коллекций:',
#                          reply_markup=generate_kb_list_for_monitoring(message.from_user.id))
    

