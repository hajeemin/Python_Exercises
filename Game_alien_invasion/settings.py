class Settings:
    """외계인 침공 설정 저장하는 클래스"""

    def __init__(self):
        """게임 설정 초기화"""
        # 화면 설정
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (15, 25, 65)

        # 우주선 설정
        self.ship_speed = 1.5

        # 탄환 설정
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (255, 30, 60)
        self.bullets_allowed = 3

        # 외계인 설정
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        # 1은 오른쪽, -1은 왼쪽
        self.fleet_direction = 1


    # def _fire_bullet(self):
    #     """새 탄환을 만들어 탄환 그룹에 추가"""
    #     if len(self.bullets) < self.settings.bullets_allowed:
    #         new_bullet = Bullet(self)
    #         self.bullets.add(new_bullet)
