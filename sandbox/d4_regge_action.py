"""Helper for d4_regge_static_look.py: Regge's action from squared edge lengths, with automatic differentiation.

S_R = sum over triangles h of (area of h) x (deficit angle at h),
deficit angle = 2 pi - sum of the dihedral angles at h of the 4-simplices that contain h
(Regge and Williams 2000, section I.A; Kulkarni 2026, Eq. (1)).

The dihedral angles of one 4-simplex come from its ten squared edge lengths: Gram matrix of the four edge
vectors out of corner 0, its inverse (the Gram matrix of the gradients of the barycentric coordinates), and
cos(angle between the faces opposite corners i and j) = - w_i.w_j / (|w_i| |w_j|), with w_0 = -(w_1+..+w_4).
The area of a triangle from its squared sides a, b, c: 16 A^2 = 2(ab + bc + ca) - a^2 - b^2 - c^2 (Heron).

Needs jax (a throwaway environment), in 64-bit mode.
"""
import jax
import jax.numpy as jnp
import numpy as np

jax.config.update("jax_enable_x64", True)

from d4_regge_complex import PAIRS  # noqa: E402

_I = np.array([i for i, _ in PAIRS])
_J = np.array([j for _, j in PAIRS])
_E = np.vstack([-np.ones((1, 4)), np.eye(4)])


def make_functions(cx):
    simp_edges = jnp.asarray(cx["simp_edges"])
    simp_hinges = jnp.asarray(cx["simp_hinges"]).ravel()
    hinge_edges = jnp.asarray(cx["hinge_edges"])
    ns = cx["n_simplices"]
    nh = int(cx["hinge_edges"].shape[0])
    E = jnp.asarray(_E)

    def areas_and_deficits(L):
        Ls = L[simp_edges]
        D = jnp.zeros((ns, 5, 5)).at[:, _I, _J].set(Ls)
        D = D + jnp.transpose(D, (0, 2, 1))
        G = 0.5 * (D[:, 0, 1:, None] + D[:, 0, None, 1:] - D[:, 1:, 1:])
        Q = jnp.einsum("ia,nab,jb->nij", E, jnp.linalg.inv(G), E)
        diag = jnp.diagonal(Q, axis1=1, axis2=2)
        theta = jnp.arccos(-Q[:, _I, _J] / jnp.sqrt(diag[:, _I] * diag[:, _J]))
        a, b, c = L[hinge_edges[:, 0]], L[hinge_edges[:, 1]], L[hinge_edges[:, 2]]
        area = 0.25 * jnp.sqrt(2.0 * (a * b + b * c + c * a) - a * a - b * b - c * c)
        deficit = 2.0 * jnp.pi - jax.ops.segment_sum(theta.ravel(), simp_hinges, num_segments=nh)
        return area, deficit

    def action(L):
        area, deficit = areas_and_deficits(L)
        return jnp.sum(area * deficit)

    def action_frozen_deficits(L, deficit):
        area, _ = areas_and_deficits(L)
        return jnp.sum(area * deficit)

    grad = jax.jit(jax.grad(action))
    hvp = jax.jit(lambda L, v: jax.jvp(jax.grad(action), (L,), (v,))[1])
    grad_frozen = jax.jit(jax.grad(action_frozen_deficits))
    return {
        "areas_and_deficits": jax.jit(areas_and_deficits),
        "action": jax.jit(action),
        "grad": grad,
        "hvp": hvp,
        "grad_frozen": grad_frozen,
    }
