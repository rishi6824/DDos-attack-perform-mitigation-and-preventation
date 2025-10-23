"""
DDoS Attack Simulation Module

Warning: For educational purposes only.
"""

from .syn_flood import SYNFlood
from .udp_flood import UDPFlood
from .http_flood import HTTPFlood
from .dns_amplification import DNSAmplification
from .slowloris import Slowloris

__all__ = ['SYNFlood', 'UDPFlood', 'HTTPFlood', 'DNSAmplification', 'Slowloris']