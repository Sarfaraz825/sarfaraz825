"""
YouTube API Manager for video uploads, analytics, and channel management
"""

import os
import pickle
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

from .config import config

# YouTube API scopes
SCOPES = [
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.force-ssl'
]

class YouTubeManager:
    """Manager for YouTube API operations"""
    
    def __init__(self):
        self.credentials = None
        self.youtube = None
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate with YouTube API"""
        token_path = Path('token.pickle')
        creds_path = Path('credentials.json')
        
        # Load existing credentials
        if token_path.exists():
            with open(token_path, 'rb') as token:
                self.credentials = pickle.load(token)
        
        # Refresh or get new credentials
        if not self.credentials or not self.credentials.valid:
            if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                self.credentials.refresh(Request())
            elif creds_path.exists():
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(creds_path), SCOPES
                )
                self.credentials = flow.run_local_server(port=0)
            else:
                print("Warning: credentials.json not found. Some features may not work.")
                return
            
            # Save credentials
            with open(token_path, 'wb') as token:
                pickle.dump(self.credentials, token)
        
        # Build YouTube service
        if self.credentials:
            self.youtube = build('youtube', 'v3', credentials=self.credentials)
    
    def upload_video(
        self,
        video_path: str,
        title: str,
        description: str,
        tags: List[str] = None,
        category_id: str = "28",
        privacy_status: str = "private",
        thumbnail_path: str = None
    ) -> Optional[str]:
        """
        Upload a video to YouTube
        
        Args:
            video_path: Path to video file
            title: Video title
            description: Video description
            tags: List of tags
            category_id: YouTube category ID
            privacy_status: public, private, or unlisted
            thumbnail_path: Path to thumbnail image
            
        Returns:
            Video ID if successful, None otherwise
        """
        if not self.youtube:
            print("YouTube API not authenticated")
            return None
        
        try:
            body = {
                'snippet': {
                    'title': title,
                    'description': description,
                    'tags': tags or [],
                    'categoryId': category_id
                },
                'status': {
                    'privacyStatus': privacy_status,
                    'selfDeclaredMadeForKids': False
                }
            }
            
            # Create media upload
            media = MediaFileUpload(
                video_path,
                chunksize=-1,
                resumable=True,
                mimetype='video/*'
            )
            
            # Execute upload
            request = self.youtube.videos().insert(
                part='snippet,status',
                body=body,
                media_body=media
            )
            
            response = None
            while response is None:
                status, response = request.next_chunk()
                if status:
                    print(f"Upload progress: {int(status.progress() * 100)}%")
            
            video_id = response['id']
            print(f"Video uploaded successfully! Video ID: {video_id}")
            
            # Upload thumbnail if provided
            if thumbnail_path and Path(thumbnail_path).exists():
                self.set_thumbnail(video_id, thumbnail_path)
            
            return video_id
            
        except HttpError as e:
            print(f"An HTTP error occurred: {e}")
            return None
        except Exception as e:
            print(f"An error occurred: {e}")
            return None
    
    def set_thumbnail(self, video_id: str, thumbnail_path: str) -> bool:
        """
        Set custom thumbnail for a video
        
        Args:
            video_id: YouTube video ID
            thumbnail_path: Path to thumbnail image
            
        Returns:
            True if successful, False otherwise
        """
        if not self.youtube:
            return False
        
        try:
            self.youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(thumbnail_path)
            ).execute()
            
            print(f"Thumbnail set successfully for video {video_id}")
            return True
            
        except HttpError as e:
            print(f"Error setting thumbnail: {e}")
            return False
    
    def update_video_metadata(
        self,
        video_id: str,
        title: str = None,
        description: str = None,
        tags: List[str] = None
    ) -> bool:
        """
        Update video metadata
        
        Args:
            video_id: YouTube video ID
            title: New title
            description: New description
            tags: New tags
            
        Returns:
            True if successful, False otherwise
        """
        if not self.youtube:
            return False
        
        try:
            # Get current video details
            video_response = self.youtube.videos().list(
                part='snippet',
                id=video_id
            ).execute()
            
            if not video_response['items']:
                print(f"Video {video_id} not found")
                return False
            
            snippet = video_response['items'][0]['snippet']
            
            # Update with new values
            if title:
                snippet['title'] = title
            if description:
                snippet['description'] = description
            if tags:
                snippet['tags'] = tags
            
            # Update video
            self.youtube.videos().update(
                part='snippet',
                body={
                    'id': video_id,
                    'snippet': snippet
                }
            ).execute()
            
            print(f"Video metadata updated for {video_id}")
            return True
            
        except HttpError as e:
            print(f"Error updating metadata: {e}")
            return False
    
    def get_video_analytics(self, video_id: str) -> Dict:
        """
        Get analytics for a specific video
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Dictionary with video statistics
        """
        if not self.youtube:
            return {}
        
        try:
            response = self.youtube.videos().list(
                part='statistics,snippet',
                id=video_id
            ).execute()
            
            if not response['items']:
                return {}
            
            video = response['items'][0]
            stats = video.get('statistics', {})
            snippet = video.get('snippet', {})
            
            return {
                'video_id': video_id,
                'title': snippet.get('title', ''),
                'published_at': snippet.get('publishedAt', ''),
                'views': int(stats.get('viewCount', 0)),
                'likes': int(stats.get('likeCount', 0)),
                'comments': int(stats.get('commentCount', 0)),
                'favorites': int(stats.get('favoriteCount', 0))
            }
            
        except HttpError as e:
            print(f"Error getting analytics: {e}")
            return {}
    
    def get_channel_analytics(self) -> Dict:
        """
        Get channel-level analytics
        
        Returns:
            Dictionary with channel statistics
        """
        if not self.youtube:
            return {}
        
        try:
            response = self.youtube.channels().list(
                part='statistics,snippet',
                mine=True
            ).execute()
            
            if not response['items']:
                return {}
            
            channel = response['items'][0]
            stats = channel.get('statistics', {})
            snippet = channel.get('snippet', {})
            
            return {
                'channel_id': channel['id'],
                'title': snippet.get('title', ''),
                'subscribers': int(stats.get('subscriberCount', 0)),
                'total_views': int(stats.get('viewCount', 0)),
                'total_videos': int(stats.get('videoCount', 0))
            }
            
        except HttpError as e:
            print(f"Error getting channel analytics: {e}")
            return {}
    
    def get_comments(self, video_id: str, max_results: int = 100) -> List[Dict]:
        """
        Get comments for a video
        
        Args:
            video_id: YouTube video ID
            max_results: Maximum number of comments to retrieve
            
        Returns:
            List of comment dictionaries
        """
        if not self.youtube:
            return []
        
        try:
            comments = []
            request = self.youtube.commentThreads().list(
                part='snippet',
                videoId=video_id,
                maxResults=min(max_results, 100),
                textFormat='plainText'
            )
            
            while request and len(comments) < max_results:
                response = request.execute()
                
                for item in response['items']:
                    comment = item['snippet']['topLevelComment']['snippet']
                    comments.append({
                        'author': comment['authorDisplayName'],
                        'text': comment['textDisplay'],
                        'likes': comment['likeCount'],
                        'published_at': comment['publishedAt']
                    })
                
                request = self.youtube.commentThreads().list_next(request, response)
            
            return comments[:max_results]
            
        except HttpError as e:
            print(f"Error getting comments: {e}")
            return []
    
    def reply_to_comment(self, comment_id: str, reply_text: str) -> bool:
        """
        Reply to a comment
        
        Args:
            comment_id: Comment ID
            reply_text: Reply text
            
        Returns:
            True if successful, False otherwise
        """
        if not self.youtube:
            return False
        
        try:
            self.youtube.comments().insert(
                part='snippet',
                body={
                    'snippet': {
                        'parentId': comment_id,
                        'textOriginal': reply_text
                    }
                }
            ).execute()
            
            print(f"Reply posted to comment {comment_id}")
            return True
            
        except HttpError as e:
            print(f"Error replying to comment: {e}")
            return False

# Global YouTube manager instance
youtube_manager = YouTubeManager()
