from environs import Env

env = Env()
env.read_env()
Token = env.str('BOT_TOKEN')
DATABASE_URL = env.str('DATABASE_URL')