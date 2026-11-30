
"""
CSA Computational Architecture Benchmarking Profile

Reproducible bare-metal environments for computational
characterization of CSA operators and ML-KEM algorithms.
"""

import geni.portal as portal
import geni.rspec.pg as pg

pc = portal.Context()
request = pc.makeRequestRSpec()

# Hardware selection
pc.defineParameter(
    "hardware",
    "Physical Hardware Type",
    portal.ParameterType.STRING,
    "m400"
)

# Operating system selection
pc.defineParameter(
    "osImage",
    "Operating System Image",
    portal.ParameterType.STRING,
    "default"
)

# Number of experimental nodes
pc.defineParameter(
    "nodeCount",
    "Number of Nodes",
    portal.ParameterType.INTEGER,
    1
)

params = pc.bindParameters()

if params.nodeCount < 1:
    pc.reportError(
        portal.ParameterError(
            "At least one node is required.",
            ["nodeCount"]
        )
    )

pc.verifyParameters()

# Allocate physical computing resources
nodes = []

for i in range(params.nodeCount):

    node = request.RawPC("node{}".format(i))

    if params.hardware:
        node.hardware_type = params.hardware

    if params.osImage != "default":
        node.disk_image = params.osImage

    nodes.append(node)

# Connect multiple nodes through a LAN
if len(nodes) > 1:

    lan = request.LAN("benchmark-lan")

    for node in nodes:
        lan.addInterface(node.addInterface())

pc.printRequestRSpec(request)
