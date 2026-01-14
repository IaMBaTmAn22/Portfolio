from supabase import create_client, Client

SUPABASE_URL = "https://ztoblwpuxonostxidggi.supabase.co/"
SUPABASE_KEY = "sb_publishable_YdEUpR0xJ8tdE0DokPXCXw_ulUpCsig"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

bucket_name = "imgs2"
image_path = "cat.jpeg"

public_url = supabase.storage.from_(bucket_name).get_public_url(image_path)

print("Public URL:")
print(public_url)
