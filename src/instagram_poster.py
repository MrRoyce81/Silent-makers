import time
import requests
from .config import config


class InstagramPoster:
    """Posts content to Instagram using the Graph API"""
    
    def __init__(self, access_token=None, business_account_id=None):
        self.access_token = access_token or config.instagram_access_token
        self.business_account_id = business_account_id or config.instagram_business_account_id
        
        if not self.access_token:
            raise ValueError("Instagram access token is required")
        if not self.business_account_id:
            raise ValueError("Instagram business account ID is required")
        
        self.graph_api_version = "v18.0"
        self.base_url = f"https://graph.facebook.com/{self.graph_api_version}"
    
    def post_ad(self, image_path, caption):
        """
        Post an ad to Instagram
        
        Args:
            image_path: Path to the image file
            caption: Caption text with hashtags
            
        Returns:
            dict: API response with post details
        """
        print("📱 Starting Instagram posting process...\n")
        
        print("1️⃣  Uploading image to Instagram...")
        container_id = self._create_media_container(image_path, caption)
        
        print("2️⃣  Publishing post...")
        post_id = self._publish_media(container_id)
        
        print(f"✅ Successfully posted to Instagram!")
        print(f"📊 Post ID: {post_id}")
        
        return {
            "success": True,
            "post_id": post_id,
            "container_id": container_id
        }
    
    def _create_media_container(self, image_path, caption):
        """
        Step 1: Create a media container (upload image)
        
        Returns:
            str: Container ID
        """
        url = f"{self.base_url}/{self.business_account_id}/media"
        
        with open(image_path, 'rb') as image_file:
            files = {
                'image': image_file
            }
            
            data = {
                'caption': caption,
                'access_token': self.access_token
            }
            
            response = requests.post(url, data=data, files=files)
        
        if response.status_code != 200:
            error_msg = response.json().get('error', {}).get('message', 'Unknown error')
            raise Exception(f"Failed to create media container: {error_msg}")
        
        container_id = response.json().get('id')
        print(f"   ✓ Image uploaded (Container ID: {container_id})")
        
        time.sleep(2)
        
        return container_id
    
    def _publish_media(self, container_id):
        """
        Step 2: Publish the media container
        
        Args:
            container_id: The container ID from step 1
            
        Returns:
            str: Published post ID
        """
        url = f"{self.base_url}/{self.business_account_id}/media_publish"
        
        data = {
            'creation_id': container_id,
            'access_token': self.access_token
        }
        
        response = requests.post(url, data=data)
        
        if response.status_code != 200:
            error_msg = response.json().get('error', {}).get('message', 'Unknown error')
            raise Exception(f"Failed to publish media: {error_msg}")
        
        post_id = response.json().get('id')
        print(f"   ✓ Post published (Post ID: {post_id})")
        
        return post_id
    
    def get_post_info(self, post_id):
        """
        Get information about a published post
        
        Args:
            post_id: The Instagram post ID
            
        Returns:
            dict: Post information
        """
        url = f"{self.base_url}/{post_id}"
        
        params = {
            'fields': 'id,caption,media_type,media_url,permalink,timestamp',
            'access_token': self.access_token
        }
        
        response = requests.get(url, params=params)
        
        if response.status_code != 200:
            error_msg = response.json().get('error', {}).get('message', 'Unknown error')
            raise Exception(f"Failed to get post info: {error_msg}")
        
        return response.json()
    
    def verify_credentials(self):
        """
        Verify that the Instagram credentials are valid
        
        Returns:
            bool: True if credentials are valid
        """
        url = f"{self.base_url}/{self.business_account_id}"
        
        params = {
            'fields': 'id,username',
            'access_token': self.access_token
        }
        
        try:
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Connected to Instagram account: @{data.get('username')}")
                return True
            else:
                print(f"❌ Invalid Instagram credentials")
                return False
                
        except Exception as e:
            print(f"❌ Error verifying credentials: {str(e)}")
            return False
