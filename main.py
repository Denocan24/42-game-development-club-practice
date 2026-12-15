from ft_gravity.parser import build_parser
from ft_gravity.ft_gravity import ft_gravity
from ft_gravity.output import output

def main():
    parser = build_parser()
    args = parser.parse_args()

    output(ft_gravity(*[arg[1] for arg in args._get_kwargs()]))

main()