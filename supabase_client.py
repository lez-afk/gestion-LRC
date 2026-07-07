from supabase import create_client

SUPABASE_URL = "https://cjrxfaxmunljicgnclhy.supabase.co"
SUPABASE_KEY = "sb_secret_J2a_6KJxlNRfMyxCwAjc5g_kCdKHJX_"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)