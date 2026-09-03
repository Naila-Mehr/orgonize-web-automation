"""
Newsfeed page object for viewing and interacting with user feeds.
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class NewsfeedPage(BasePage):
    """Newsfeed page for browsing and interacting with feed items."""

    def __init__(self, page: Page):
        super().__init__(page)

        # Navigation and main elements
        self.newsfeed_menu = page.locator(
            '[data-nav-item-name="Newsfeed"], a:has-text("Newsfeed"), button:has-text("Newsfeed")'
        )
        self.newsfeed_heading = page.get_by_role("heading", name="Newsfeed")
        
        # Feed items
        self.feed_items = page.locator('[data-testid="feed-item"], .feed-item, article')
        self.feed_item_content = page.locator('[data-testid="feed-content"], .feed-content')
        self.empty_state = page.locator(
            '[data-testid="empty-feed-state"], .empty-state, text=/No posts yet/i'
        )
        
        # Feed interactions
        self.like_button = page.locator('[data-testid="feed-like-btn"], button:has-text("Like")')
        self.comment_button = page.locator('[data-testid="feed-comment-btn"], button:has-text("Comment")')
        self.share_button = page.locator('[data-testid="feed-share-btn"], button:has-text("Share")')
        
        # Feed filtering and sorting
        self.filter_dropdown = page.locator('[data-testid="feed-filter"], .filter-dropdown')
        self.sort_dropdown = page.locator('[data-testid="feed-sort"], .sort-dropdown')
        self.sort_recent = page.get_by_role("option", name="Most Recent")
        self.sort_popular = page.get_by_role("option", name="Most Popular")
        
        # Create post
        self.create_post_button = page.locator(
            '[data-testid="create-post-btn"], button:has-text("Create Post"), button:has-text("New Post")'
        )
        self.post_input = page.locator(
            '[data-testid="post-input"], textarea:has-placeholder("What.*mind")'
        )
        self.post_submit = page.locator('[data-testid="post-submit"], button:has-text("Post")')
        
        # Post card elements
        self.post_author = page.locator('[data-testid="post-author"]')
        self.post_timestamp = page.locator('[data-testid="post-timestamp"]')
        self.post_text = page.locator('[data-testid="post-text"]')
        self.post_image = page.locator('[data-testid="post-image"]')

    def navigate_to_newsfeed(self) -> None:
        """Navigate to newsfeed page."""
        self.logger.info("Navigating to Newsfeed page")
        
        expect(self.newsfeed_menu).to_be_visible()
        expect(self.newsfeed_menu).to_be_enabled()
        
        with self.page.expect_response(
            lambda r: "GetFeed" in r.url or "feed" in r.url.lower() and r.ok
        ):
            self.newsfeed_menu.click()
        
        expect(self.newsfeed_heading).to_be_visible(timeout=15000)
        self.logger.info("Successfully navigated to Newsfeed page")

    def is_newsfeed_page_visible(self) -> bool:
        """Check if newsfeed page is visible."""
        self.logger.info("Checking if newsfeed page is visible")
        try:
            self.newsfeed_heading.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return False

    def get_feed_items_count(self) -> int:
        """Get count of feed items."""
        self.logger.info("Getting feed items count")
        count = self.feed_items.count()
        self.logger.info(f"Found {count} feed items")
        return count

    def is_empty_state_visible(self) -> bool:
        """Check if empty state is visible (no posts)."""
        self.logger.info("Checking if empty state is visible")
        try:
            self.empty_state.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return False

    def like_first_post(self) -> None:
        """Like the first feed item."""
        self.logger.info("Liking first post")
        
        first_like_button = self.page.locator(
            f'article:first-child [data-testid="feed-like-btn"]'
        )
        expect(first_like_button).to_be_visible()
        expect(first_like_button).to_be_enabled()
        
        first_like_button.click()
        self.logger.info("First post liked")

    def comment_on_first_post(self, comment_text: str) -> None:
        """Add a comment to the first feed item."""
        self.logger.info(f"Adding comment to first post: {comment_text}")
        
        first_comment_button = self.page.locator(
            f'article:first-child [data-testid="feed-comment-btn"]'
        )
        expect(first_comment_button).to_be_visible()
        expect(first_comment_button).to_be_enabled()
        
        first_comment_button.click()
        
        comment_input = self.page.locator('[data-testid="comment-input"], textarea')
        expect(comment_input).to_be_visible(timeout=5000)
        comment_input.fill(comment_text)
        
        comment_submit = self.page.locator('[data-testid="comment-submit"], button:has-text("Post")')
        expect(comment_submit).to_be_visible()
        expect(comment_submit).to_be_enabled()
        comment_submit.click()
        
        self.logger.info("Comment added successfully")

    def share_first_post(self) -> None:
        """Share the first feed item."""
        self.logger.info("Sharing first post")
        
        first_share_button = self.page.locator(
            f'article:first-child [data-testid="feed-share-btn"]'
        )
        expect(first_share_button).to_be_visible()
        expect(first_share_button).to_be_enabled()
        
        first_share_button.click()
        self.logger.info("Share dialog opened")

    def sort_by_most_recent(self) -> None:
        """Sort feed by most recent."""
        self.logger.info("Sorting feed by most recent")
        
        expect(self.sort_dropdown).to_be_visible()
        self.sort_dropdown.click()
        
        expect(self.sort_recent).to_be_visible(timeout=5000)
        self.sort_recent.click()
        
        self.logger.info("Feed sorted by most recent")

    def sort_by_most_popular(self) -> None:
        """Sort feed by most popular."""
        self.logger.info("Sorting feed by most popular")
        
        expect(self.sort_dropdown).to_be_visible()
        self.sort_dropdown.click()
        
        expect(self.sort_popular).to_be_visible(timeout=5000)
        self.sort_popular.click()
        
        self.logger.info("Feed sorted by most popular")

    def open_create_post_dialog(self) -> None:
        """Open create post dialog."""
        self.logger.info("Opening create post dialog")
        
        expect(self.create_post_button).to_be_visible()
        expect(self.create_post_button).to_be_enabled()
        self.create_post_button.click()
        
        expect(self.post_input).to_be_visible(timeout=5000)
        self.logger.info("Create post dialog opened")

    def create_post(self, post_text: str) -> None:
        """Create a new post."""
        self.logger.info(f"Creating post with text: {post_text}")
        
        self.open_create_post_dialog()
        
        expect(self.post_input).to_be_editable()
        self.post_input.fill(post_text)
        
        expect(self.post_submit).to_be_visible()
        expect(self.post_submit).to_be_enabled()
        
        with self.page.expect_response(
            lambda r: "CreatePost" in r.url or "post" in r.url.lower() and r.ok
        ):
            self.post_submit.click()
        
        self.logger.info("Post created successfully")

    def scroll_to_load_more_posts(self) -> None:
        """Scroll down to load more posts."""
        self.logger.info("Scrolling to load more posts")
        self.page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        self.page.wait_for_timeout(1000)
        self.logger.info("Scrolled to load more posts")

    def get_first_post_author(self) -> str:
        """Get the author name of the first post."""
        self.logger.info("Getting first post author")
        first_post_author = self.page.locator('article:first-child [data-testid="post-author"]')
        author_text = first_post_author.text_content()
        self.logger.info(f"First post author: {author_text}")
        return author_text

    def get_first_post_text(self) -> str:
        """Get the text content of the first post."""
        self.logger.info("Getting first post text")
        first_post_text = self.page.locator('article:first-child [data-testid="post-text"]')
        post_text = first_post_text.text_content()
        self.logger.info(f"First post text: {post_text}")
        return post_text

    def wait_for_feed_to_load(self) -> None:
        """Wait for feed content to load."""
        self.logger.info("Waiting for feed to load")
        try:
            self.feed_items.first.wait_for(state="visible", timeout=10000)
        except Exception:
            self.logger.info("Feed items not found; might be empty state")
        self.logger.info("Feed loading complete")
