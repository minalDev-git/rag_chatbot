import "../css/baymax.css";

export default function BaymaxRobot() {
  return (
    <div className="robotRoot">
      <div className="robotAura"></div>

      <div className="floatingRing ring1"></div>
      <div className="floatingRing ring2"></div>

      <div className="robot">
        {/* ================= HEAD ================= */}

        <div className="robotHead">
          <div className="face">
            <span className="eye"></span>

            <span className="connector"></span>

            <span className="eye"></span>
          </div>
        </div>

        {/* ================= BODY ================= */}

        <div className="robotBody">
          {/* LEFT ARM */}

          <div className="arm leftArm">
            <div className="upperArm"></div>

            <div className="lowerArm">
              <div className="hand"></div>
            </div>
          </div>

          {/* TORSO */}

          <div className="torso">
            <div className="chestGlow"></div>

            <div className="belly"></div>
          </div>

          {/* RIGHT ARM */}

          <div className="arm rightArm">
            <div className="upperArm"></div>

            <div className="lowerArm">
              <div className="hand"></div>
            </div>
          </div>
        </div>

        {/* ================= LEGS ================= */}

        <div className="legs">
          <div className="leg leftLeg">
            <div className="foot"></div>
          </div>

          <div className="leg rightLeg">
            <div className="foot"></div>
          </div>
        </div>
      </div>

      {/* Floating particles */}

      <span className="particle p1"></span>
      <span className="particle p2"></span>
      <span className="particle p3"></span>
      <span className="particle p4"></span>
      <span className="particle p5"></span>
    </div>
  );
}
