from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Allowed MAC addresses
ALLOWED_HOSTS = {
    "00:00:00:00:00:01",
    "00:00:00:00:00:02"
}

def _handle_PacketIn(event):
    packet = event.parsed
    src = str(packet.src)

    msg = of.ofp_flow_mod()
    msg.match.dl_src = packet.src

    # ✅ Allow ARP always (IMPORTANT)
    if packet.type == 0x806:
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)
        return

    # ✅ Access Control Logic
    if src in ALLOWED_HOSTS:
        log.info(f"ALLOWED: {src}")
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    else:
        log.info(f"BLOCKED: {src}")
        # No action = DROP

    event.connection.send(msg)

def launch():
    log.info("Starting SDN Access Control App")
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
