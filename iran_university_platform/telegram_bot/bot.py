import os, logging, httpx
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN=os.getenv('BOT_TOKEN')
API=os.getenv('API_BASE_URL','http://127.0.0.1:8000/api')
logging.basicConfig(level=logging.INFO)

TEXT={
 'fa':{'welcome':'به راه دانشگاه خوش آمدید. زبان خود را انتخاب کنید:','menu':'از منوی زیر استفاده کنید.','search':'نام رشته یا دانشگاه را بفرستید.','consult':'برای درخواست مشاوره، نام و راه ارتباطی خود را در یک پیام ارسال کنید.','help':'/start شروع مجدد\\n/lang تغییر زبان'},
 'ar':{'welcome':'مرحباً بك في منصة راه دانشگاه. اختر لغتك:','menu':'اختر أحد الخيارات التالية.','search':'أرسل اسم التخصص أو الجامعة.','consult':'لطلب استشارة، أرسل اسمك وطريقة التواصل.','help':'/start للبدء\\n/lang لتغيير اللغة'},
 'en':{'welcome':'Welcome to University Path. Choose your language:','menu':'Choose an option below.','search':'Send a university or study field name.','consult':'To request an advising session, send your name and contact details.','help':'/start to restart\\n/lang to change language'}
}
async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    kb=[[InlineKeyboardButton('فارسی',callback_data='lang_fa'),InlineKeyboardButton('العربية',callback_data='lang_ar'),InlineKeyboardButton('English',callback_data='lang_en')]]
    await update.message.reply_text('Choose your language / زبان خود را انتخاب کنید',reply_markup=InlineKeyboardMarkup(kb))
async def callback(update:Update,context:ContextTypes.DEFAULT_TYPE):
    q=update.callback_query; await q.answer()
    if q.data.startswith('lang_'):
        lang=q.data.split('_')[1]; context.user_data['lang']=lang
        kb=[[InlineKeyboardButton({'fa':'جست‌وجوی دانشگاه','ar':'ابحث عن جامعة','en':'Find a university'}[lang],callback_data='search')],
            [InlineKeyboardButton({'fa':'درخواست مشاوره','ar':'طلب استشارة','en':'Request advising'}[lang],callback_data='consult')]]
        await q.edit_message_text(TEXT[lang]['welcome']+'\\n\\n'+TEXT[lang]['menu'],reply_markup=InlineKeyboardMarkup(kb))
    elif q.data in ('search','consult'):
        context.user_data['mode']=q.data; lang=context.user_data.get('lang','fa')
        await q.message.reply_text(TEXT[lang][q.data])
async def message(update:Update,context:ContextTypes.DEFAULT_TYPE):
    lang=context.user_data.get('lang','fa'); mode=context.user_data.get('mode')
    text=update.message.text or ''
    if mode=='search':
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                r=await client.get(f'{API}/universities/',params={'search':text})
                data=r.json(); items=data.get('results',data) if isinstance(data,dict) else data
            if not items: await update.message.reply_text('موردی پیدا نشد. / No results found.'); return
            lines=[]
            for u in items[:8]:
                lines.append(f"🎓 {u.get('name_fa','')} — {u.get('city_name','')}")
            await update.message.reply_text('\\n'.join(lines))
        except Exception:
            await update.message.reply_text('در حال حاضر دریافت اطلاعات ممکن نیست. لطفاً بعداً تلاش کنید.')
    elif mode=='consult':
        await update.message.reply_text('درخواست شما دریافت شد. برای ثبت نهایی، فرم مشاوره وب‌سایت در نسخه تکمیلی به این بخش متصل می‌شود.')
        context.user_data['mode']=None
    else:
        await update.message.reply_text(TEXT[lang]['menu'])
def main():
    if not TOKEN: raise RuntimeError('Set BOT_TOKEN environment variable first')
    app=Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start',start))
    app.add_handler(CallbackQueryHandler(callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,message))
    app.run_polling()
if __name__=='__main__': main()
