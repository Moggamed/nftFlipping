from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

restart_monitoring_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='Перезапустить',
                callback_data='restart_monitoring_button'
            )
        ]
    ]
)

def back_kb(text: str = 'Назад', path: str = 'main'):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=text,
                    callback_data=f'back_{path}'
                )
            ]
        ]
    )


def confirm_buy_kb(dct_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='Подтвердить',
                    callback_data=f'confirm_buy={dct_id}'
                )
            ],
            [
                InlineKeyboardButton(
                    text='Назад',
                    callback_data=f'back_gift_{dct_id}'
                )
            ]
        ]
    )