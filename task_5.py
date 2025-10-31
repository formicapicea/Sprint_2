class Results:
    def __init__(self, victories, draws, losses):
        self.victories = victories
        self.draws = draws
        self.losses = losses

class Football(Results):
    def number_of_wins(self):
        return f'Футбольных побед: {str(self.victories)}'

    def number_of_draws(self):
        return f'Футбольных ничьих: {str(self.draws)}'

    def number_of_losses(self):
        return f'Футбольных поражений: {str(self.losses)}'


class Hockey(Results):
    def number_of_wins(self):
        return f'Хоккейных побед: {str(self.victories)}'

    def number_of_draws(self):
        return f'Хоккейных ничьих: {str(self.draws)}'

    def number_of_losses(self):
        return f'Хоккейных поражений: {str(self.losses)}'

    def total_points(self):
        return f'Общее количество очков: {str(self.victories * 2 + self.draws)}'

football_team = Football(2, 2, 2)
hockey_team = Hockey(2, 2, 2)

for team in (football_team, hockey_team):
    print(team.number_of_wins())
    print(team.number_of_draws())
    print(team.number_of_losses())
    if team == hockey_team:
        print(team.total_points())
