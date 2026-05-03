import pygame.font


class Scoreboard:
    """Display ship count, alien kill count, and game-over message."""

    def __init__(self, ai_game):
        """Initialize scoreboard attributes."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 36)
        self.game_over_font = pygame.font.SysFont(None, 72)

        self.prep_scoreboard()

    def prep_scoreboard(self):
        """Prepare all scoreboard images."""
        self.prep_ships()
        self.prep_aliens_destroyed()
        self.prep_game_over()

    def prep_ships(self):
        """Turn the number of ships remaining into a rendered image."""
        ships_str = f"Ships Remaining: {self.stats.ships_left}"
        self.ships_image = self.font.render(
            ships_str,
            True,
            self.text_color,
            self.settings.bg_color
        )

        self.ships_rect = self.ships_image.get_rect()
        self.ships_rect.left = 20
        self.ships_rect.top = 20

    def prep_aliens_destroyed(self):
        """Turn the number of destroyed aliens into a rendered image."""
        aliens_str = f"Aliens Destroyed: {self.stats.aliens_destroyed}"
        self.aliens_image = self.font.render(
            aliens_str,
            True,
            self.text_color,
            self.settings.bg_color
        )

        self.aliens_rect = self.aliens_image.get_rect()
        self.aliens_rect.left = 20
        self.aliens_rect.top = self.ships_rect.bottom + 10

    def prep_game_over(self):
        """Prepare the game-over message."""
        game_over_str = "GAME OVER - Press Q to Quit"
        self.game_over_image = self.game_over_font.render(
            game_over_str,
            True,
            self.text_color,
            self.settings.bg_color
        )

        self.game_over_rect = self.game_over_image.get_rect()
        self.game_over_rect.center = self.screen_rect.center

    def show_scoreboard(self):
        """Draw the scoreboard to the screen."""
        self.screen.blit(self.ships_image, self.ships_rect)
        self.screen.blit(self.aliens_image, self.aliens_rect)

        if not self.stats.game_active:
            self.screen.blit(self.game_over_image, self.game_over_rect)
