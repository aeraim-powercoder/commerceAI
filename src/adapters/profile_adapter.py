from src.ports import UserProfilePort, UserProfile

class MockProfileAdapter(UserProfilePort):
    def get_profile(self, user_id: str) -> UserProfile:
        # Mocking a remote secure server fetch
        return UserProfile(
            user_id=user_id,
            name="Test User",
            preferences={
                "preferred_brands": ["Samsung", "LG", "Logitech"],
                "price_sensitivity": "value-for-money",
                "hobbies": ["gaming", "hiking"]
            }
        )
