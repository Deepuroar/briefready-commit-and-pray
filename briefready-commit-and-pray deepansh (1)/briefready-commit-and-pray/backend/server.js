const express = require("express");
const cors = require("cors");

const app = express();

app.use(cors());
app.use(express.json());

app.get("/", (req, res) => {
    res.send("BriefReady Backend is Running!");
});

app.get("/api/health", (req, res) => {
    res.json({
        status: "success",
        message: "Backend connected successfully!"
    });
});
app.post("/api/analyze", (req, res) => {
    const { projectDescription } = req.body;

    if (!projectDescription) {
        return res.status(400).json({
            error: "Project description is required"
        });
    }

    res.json({
        status: "success",
        originalRequest: projectDescription,
        message: "Project received successfully!"
    });
});
app.listen(5000, () => {
    console.log("Server running on port 5000");
});