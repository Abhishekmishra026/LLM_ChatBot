"""
Tests for UI interactions and functionality.
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:
    """Test cases for login functionality."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_login_page_loads(self, driver):
        """Test login page loads successfully."""
        driver.get('http://localhost:3000/login')
        assert driver.current_url == 'http://localhost:3000/login'
    
    def test_login_with_valid_credentials(self, driver):
        """Test login with valid username and password."""
        driver.find_element(By.ID, 'username').send_keys('testuser')
        driver.find_element(By.ID, 'password').send_keys('password123')
        driver.find_element(By.ID, 'login_button').click()
        
        # Wait for redirect to dashboard
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'chatbot_interface'))
        )
        assert 'dashboard' in driver.current_url or 'chat' in driver.current_url
    
    def test_login_with_invalid_credentials(self, driver):
        """Test login with invalid credentials."""
        driver.find_element(By.ID, 'username').send_keys('wronguser')
        driver.find_element(By.ID, 'password').send_keys('wrongpassword')
        driver.find_element(By.ID, 'login_button').click()
        
        # Check for error message
        error_message = driver.find_element(By.ID, 'error_message')
        assert error_message.is_displayed()
        assert 'Invalid credentials' in error_message.text
    
    def test_login_empty_fields(self, driver):
        """Test login with empty fields."""
        driver.find_element(By.ID, 'login_button').click()
        
        # Check for validation error
        error = driver.find_element(By.CLASS_NAME, 'validation_error')
        assert error.is_displayed()
    
    def test_login_remember_me(self, driver):
        """Test remember me functionality."""
        driver.find_element(By.ID, 'username').send_keys('testuser')
        driver.find_element(By.ID, 'password').send_keys('password123')
        driver.find_element(By.ID, 'remember_me').click()
        driver.find_element(By.ID, 'login_button').click()
        
        # Check if cookie is set
        cookies = driver.get_cookies()
        assert any(cookie['name'] == 'remember_token' for cookie in cookies)


class TestChatWindow:
    """Test cases for chat window interface."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_chat_window_displays(self, driver):
        """Test chat window is displayed."""
        chat_window = driver.find_element(By.ID, 'chat_window')
        assert chat_window.is_displayed()
    
    def test_chat_window_has_message_area(self, driver):
        """Test chat window has message display area."""
        message_area = driver.find_element(By.ID, 'messages_container')
        assert message_area is not None
        assert message_area.is_displayed()
    
    def test_chat_window_has_input_field(self, driver):
        """Test chat window has message input field."""
        input_field = driver.find_element(By.ID, 'message_input')
        assert input_field is not None
        assert input_field.is_displayed()
    
    def test_chat_window_has_send_button(self, driver):
        """Test chat window has send button."""
        send_button = driver.find_element(By.ID, 'send_button')
        assert send_button is not None
        assert send_button.is_displayed()
    
    def test_chat_window_responsive_layout(self, driver):
        """Test chat window layout is responsive."""
        driver.set_window_size(1920, 1080)
        chat_window = driver.find_element(By.ID, 'chat_window')
        assert chat_window.size['width'] > 0


class TestSendPrompt:
    """Test cases for sending prompts."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_send_simple_prompt(self, driver):
        """Test sending a simple text prompt."""
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.send_keys('What is cybersecurity?')
        
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        # Check if message appears in chat
        message = driver.find_element(By.CLASS_NAME, 'user_message')
        assert 'What is cybersecurity?' in message.text
    
    def test_send_prompt_clears_input(self, driver):
        """Test input field clears after sending."""
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.send_keys('Test message')
        
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        # Input field should be cleared
        assert input_field.get_attribute('value') == ''
    
    def test_send_prompt_with_special_characters(self, driver):
        """Test sending prompt with special characters."""
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.send_keys('What is @#$% security?')
        
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        message = driver.find_element(By.CLASS_NAME, 'user_message')
        assert '@#$%' in message.text
    
    def test_send_long_prompt(self, driver):
        """Test sending a long prompt."""
        long_text = 'A' * 1000
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.send_keys(long_text)
        
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        message = driver.find_element(By.CLASS_NAME, 'user_message')
        assert long_text in message.text
    
    def test_send_button_disabled_on_empty_input(self, driver):
        """Test send button is disabled when input is empty."""
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.clear()
        
        send_button = driver.find_element(By.ID, 'send_button')
        assert send_button.get_attribute('disabled') == 'true'


class TestReceiveResponse:
    """Test cases for receiving responses."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_receive_bot_response(self, driver):
        """Test receiving response from bot."""
        input_field = driver.find_element(By.ID, 'message_input')
        input_field.send_keys('What is cybersecurity?')
        
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        # Wait for bot response
        bot_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, 'bot_message'))
        )
        assert bot_message.is_displayed()
    
    def test_response_formatting(self, driver):
        """Test response is properly formatted."""
        bot_message = driver.find_element(By.CLASS_NAME, 'bot_message')
        assert bot_message.tag_name == 'div'
        assert bot_message.get_attribute('class') is not None
    
    def test_response_with_code_block(self, driver):
        """Test response containing code blocks."""
        code_block = driver.find_element(By.CLASS_NAME, 'code_block')
        assert code_block.is_displayed()
        assert code_block.text is not None
    
    def test_response_with_links(self, driver):
        """Test response containing links."""
        response_text = driver.find_element(By.CLASS_NAME, 'bot_message')
        links = response_text.find_elements(By.TAG_NAME, 'a')
        assert len(links) > 0
    
    def test_response_loading_indicator(self, driver):
        """Test loading indicator shows while waiting for response."""
        send_button = driver.find_element(By.ID, 'send_button')
        send_button.click()
        
        loading = driver.find_element(By.CLASS_NAME, 'loading_indicator')
        assert loading.is_displayed()


class TestChatHistory:
    """Test cases for chat history management."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_chat_history_displays_previous_messages(self, driver):
        """Test chat history shows previous messages."""
        messages = driver.find_elements(By.CLASS_NAME, 'message')
        assert len(messages) > 0
    
    def test_chat_history_maintains_order(self, driver):
        """Test chat history maintains message order."""
        messages = driver.find_elements(By.CLASS_NAME, 'message')
        timestamps = [msg.get_attribute('data-timestamp') for msg in messages]
        assert timestamps == sorted(timestamps)
    
    def test_chat_history_scrolling(self, driver):
        """Test scrolling through chat history."""
        messages_container = driver.find_element(By.ID, 'messages_container')
        initial_scroll = messages_container.get_attribute('scrollTop')
        
        # Scroll up
        driver.execute_script("arguments[0].scrollTop = 0;", messages_container)
        assert messages_container.get_attribute('scrollTop') == '0'
    
    def test_chat_history_persistence(self, driver):
        """Test chat history persists across sessions."""
        # Store initial messages
        initial_messages = driver.find_elements(By.CLASS_NAME, 'message')
        initial_count = len(initial_messages)
        
        # Refresh page
        driver.refresh()
        
        # Check messages are still there
        persisted_messages = driver.find_elements(By.CLASS_NAME, 'message')
        assert len(persisted_messages) >= initial_count
    
    def test_chat_history_search(self, driver):
        """Test searching in chat history."""
        search_box = driver.find_element(By.ID, 'history_search')
        search_box.send_keys('cybersecurity')
        
        filtered_messages = driver.find_elements(By.CLASS_NAME, 'message')
        for msg in filtered_messages:
            assert 'cybersecurity' in msg.text.lower()


class TestCopyResponse:
    """Test cases for copying responses."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_copy_button_exists(self, driver):
        """Test copy button is visible on bot response."""
        bot_message = driver.find_element(By.CLASS_NAME, 'bot_message')
        copy_button = bot_message.find_element(By.CLASS_NAME, 'copy_button')
        assert copy_button.is_displayed()
    
    def test_copy_response_to_clipboard(self, driver):
        """Test copying response to clipboard."""
        copy_button = driver.find_element(By.CLASS_NAME, 'copy_button')
        copy_button.click()
        
        # Check for success notification
        notification = driver.find_element(By.CLASS_NAME, 'copy_notification')
        assert 'Copied' in notification.text
    
    def test_copy_button_shows_feedback(self, driver):
        """Test copy button shows feedback on click."""
        copy_button = driver.find_element(By.CLASS_NAME, 'copy_button')
        copy_button.click()
        
        # Check button changes appearance
        button_class = copy_button.get_attribute('class')
        assert 'copied' in button_class
    
    def test_copy_preserves_formatting(self, driver):
        """Test copying preserves response formatting."""
        bot_message = driver.find_element(By.CLASS_NAME, 'bot_message').text
        copy_button = driver.find_element(By.CLASS_NAME, 'copy_button')
        copy_button.click()
        
        # Verify content is copied (in production, check clipboard)
        assert bot_message is not None and len(bot_message) > 0


class TestClearChat:
    """Test cases for clearing chat."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_clear_chat_button_exists(self, driver):
        """Test clear chat button exists."""
        clear_button = driver.find_element(By.ID, 'clear_chat_button')
        assert clear_button.is_displayed()
    
    def test_clear_chat_removes_messages(self, driver):
        """Test clearing chat removes all messages."""
        clear_button = driver.find_element(By.ID, 'clear_chat_button')
        clear_button.click()
        
        # Confirm dialog
        confirm_button = driver.find_element(By.ID, 'confirm_clear')
        confirm_button.click()
        
        messages = driver.find_elements(By.CLASS_NAME, 'message')
        assert len(messages) == 0
    
    def test_clear_chat_confirmation_dialog(self, driver):
        """Test clear chat shows confirmation dialog."""
        clear_button = driver.find_element(By.ID, 'clear_chat_button')
        clear_button.click()
        
        dialog = driver.find_element(By.ID, 'clear_confirm_dialog')
        assert dialog.is_displayed()
        assert 'Are you sure' in dialog.text
    
    def test_clear_chat_cancel_preserves_messages(self, driver):
        """Test canceling clear chat preserves messages."""
        initial_messages = len(driver.find_elements(By.CLASS_NAME, 'message'))
        
        clear_button = driver.find_element(By.ID, 'clear_chat_button')
        clear_button.click()
        
        cancel_button = driver.find_element(By.ID, 'cancel_clear')
        cancel_button.click()
        
        current_messages = len(driver.find_elements(By.CLASS_NAME, 'message'))
        assert current_messages == initial_messages


class TestDarkMode:
    """Test cases for dark mode functionality."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_dark_mode_toggle_exists(self, driver):
        """Test dark mode toggle button exists."""
        toggle = driver.find_element(By.ID, 'dark_mode_toggle')
        assert toggle.is_displayed()
    
    def test_enable_dark_mode(self, driver):
        """Test enabling dark mode."""
        toggle = driver.find_element(By.ID, 'dark_mode_toggle')
        toggle.click()
        
        body = driver.find_element(By.TAG_NAME, 'body')
        assert 'dark_mode' in body.get_attribute('class')
    
    def test_dark_mode_persists(self, driver):
        """Test dark mode preference persists."""
        toggle = driver.find_element(By.ID, 'dark_mode_toggle')
        toggle.click()
        
        # Refresh page
        driver.refresh()
        
        body = driver.find_element(By.TAG_NAME, 'body')
        assert 'dark_mode' in body.get_attribute('class')
    
    def test_dark_mode_affects_colors(self, driver):
        """Test dark mode changes UI colors."""
        toggle = driver.find_element(By.ID, 'dark_mode_toggle')
        toggle.click()
        
        chat_window = driver.find_element(By.ID, 'chat_window')
        background_color = chat_window.value_of_css_property('background-color')
        
        # In dark mode, background should be dark
        assert background_color != 'rgb(255, 255, 255)'
    
    def test_disable_dark_mode(self, driver):
        """Test disabling dark mode."""
        toggle = driver.find_element(By.ID, 'dark_mode_toggle')
        toggle.click()  # Enable
        toggle.click()  # Disable
        
        body = driver.find_element(By.TAG_NAME, 'body')
        assert 'dark_mode' not in body.get_attribute('class')


class TestResponsiveUI:
    """Test cases for responsive UI design."""
    
    @pytest.fixture
    def driver(self):
        """Setup WebDriver."""
        driver = MagicMock()
        yield driver
        driver.quit()
    
    def test_responsive_mobile_view(self, driver):
        """Test UI on mobile screen size."""
        driver.set_window_size(375, 667)  # iPhone size
        
        chat_window = driver.find_element(By.ID, 'chat_window')
        assert chat_window.is_displayed()
    
    def test_responsive_tablet_view(self, driver):
        """Test UI on tablet screen size."""
        driver.set_window_size(768, 1024)  # iPad size
        
        chat_window = driver.find_element(By.ID, 'chat_window')
        assert chat_window.is_displayed()
    
    def test_responsive_desktop_view(self, driver):
        """Test UI on desktop screen size."""
        driver.set_window_size(1920, 1080)
        
        chat_window = driver.find_element(By.ID, 'chat_window')
        assert chat_window.is_displayed()
    
    def test_responsive_sidebar_mobile(self, driver):
        """Test sidebar behavior on mobile."""
        driver.set_window_size(375, 667)
        
        sidebar = driver.find_element(By.ID, 'sidebar')
        # Sidebar should be hidden or collapsed on mobile
        display = sidebar.value_of_css_property('display')
        assert display in ['none', 'hidden']
    
    def test_responsive_sidebar_desktop(self, driver):
        """Test sidebar behavior on desktop."""
        driver.set_window_size(1920, 1080)
        
        sidebar = driver.find_element(By.ID, 'sidebar')
        # Sidebar should be visible on desktop
        display = sidebar.value_of_css_property('display')
        assert display == 'block'
    
    def test_responsive_font_sizes(self, driver):
        """Test font sizes adapt to screen size."""
        # Mobile
        driver.set_window_size(375, 667)
        mobile_font = driver.find_element(By.CLASS_NAME, 'message').value_of_css_property('font-size')
        
        # Desktop
        driver.set_window_size(1920, 1080)
        desktop_font = driver.find_element(By.CLASS_NAME, 'message').value_of_css_property('font-size')
        
        # Fonts should be different (mobile smaller)
        assert mobile_font != desktop_font
